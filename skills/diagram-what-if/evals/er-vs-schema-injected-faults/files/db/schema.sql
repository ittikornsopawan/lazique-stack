-- Dental clinic appointment system. PostgreSQL 14+. NOT executed.
-- ===== UP =====
BEGIN;
CREATE EXTENSION IF NOT EXISTS btree_gist;

CREATE TABLE branches (
  id          bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  code        text NOT NULL UNIQUE,
  name        text NOT NULL,
  address     text NOT NULL,
  phone       text,
  timezone    text NOT NULL DEFAULT 'Asia/Bangkok',
  is_active   boolean NOT NULL DEFAULT true,
  created_at  timestamptz NOT NULL DEFAULT now(),
  updated_at  timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE dentists (
  id          bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  full_name   text NOT NULL,
  license_no  text NOT NULL UNIQUE,
  phone       text,
  email       text,
  is_active   boolean NOT NULL DEFAULT true,
  created_at  timestamptz NOT NULL DEFAULT now(),
  updated_at  timestamptz NOT NULL DEFAULT now()
);

-- Dentist <-> branch (M:N). Appointments reference this pair, so a dentist
-- can only be booked at a branch they work at.
CREATE TABLE dentist_branches (
  dentist_id  bigint NOT NULL REFERENCES dentists(id) ON DELETE RESTRICT,
  branch_id   bigint NOT NULL REFERENCES branches(id) ON DELETE RESTRICT,
  is_active   boolean NOT NULL DEFAULT true,
  created_at  timestamptz NOT NULL DEFAULT now(),
  PRIMARY KEY (dentist_id, branch_id)
);
CREATE INDEX dentist_branches_branch_idx ON dentist_branches(branch_id);  -- list dentists of a branch

CREATE TABLE patients (
  id            bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  hn            text NOT NULL UNIQUE,            -- clinic-wide hospital number
  full_name     text NOT NULL,
  date_of_birth date NOT NULL CHECK (date_of_birth <= current_date),
  sex           text CHECK (sex IN ('F','M','OTHER')),
  phone         text NOT NULL,
  email         text,
  national_id   text UNIQUE,                     -- PII; encrypt at app/column level (secure-the-design)
  address       text,
  allergies     text,                            -- health data
  medical_notes text,                            -- health data
  consent_at    timestamptz,                     -- PDPA consent for health data
  deleted_at    timestamptz,                     -- soft delete / anonymize marker
  created_at    timestamptz NOT NULL DEFAULT now(),
  updated_at    timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX patients_phone_idx ON patients(phone);          -- front-desk lookup
CREATE INDEX patients_name_idx  ON patients(lower(full_name));

CREATE TABLE procedures (                           -- treatment catalog
  id          bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  code        text NOT NULL UNIQUE,
  name        text NOT NULL,
  default_minutes integer NOT NULL CHECK (default_minutes > 0),
  is_active   boolean NOT NULL DEFAULT true
);

CREATE TABLE appointments (
  id          bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  patient_id  bigint NOT NULL REFERENCES patients(id) ON DELETE RESTRICT,
  dentist_id  bigint NOT NULL,
  branch_id   bigint NOT NULL,
  starts_at   timestamptz NOT NULL,
  ends_at     timestamptz NOT NULL,
  status      text NOT NULL DEFAULT 'booked'
              CHECK (status IN ('booked','confirmed','checked_in','completed','cancelled','no_show')),
  reason      text,
  cancelled_at timestamptz,
  created_at  timestamptz NOT NULL DEFAULT now(),
  updated_at  timestamptz NOT NULL DEFAULT now(),
  CHECK (ends_at > starts_at),
  FOREIGN KEY (dentist_id, branch_id) REFERENCES dentist_branches(dentist_id, branch_id) ON DELETE RESTRICT,
  UNIQUE (id, patient_id),                          -- target for xray/treatment consistency FKs
  -- no double-booking of a dentist across ALL branches (they cannot be in two places)
  EXCLUDE USING gist (dentist_id WITH =, tstzrange(starts_at, ends_at) WITH &&)
    WHERE (status NOT IN ('cancelled','no_show'))
);
CREATE INDEX appointments_patient_idx ON appointments(patient_id, starts_at DESC);  -- patient history
CREATE INDEX appointments_branch_day_idx ON appointments(branch_id, starts_at);     -- branch day view

CREATE TABLE treatment_records (
  id            bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  appointment_id bigint NOT NULL REFERENCES appointments(id) ON DELETE RESTRICT,
  procedure_id  bigint NOT NULL REFERENCES procedures(id),
  tooth_no      text CHECK (tooth_no ~ '^[1-4][1-8]$|^[5-8][1-5]$'),  -- FDI notation
  diagnosis     text,
  notes         text,
  performed_by  bigint NOT NULL REFERENCES dentists(id),
  created_at    timestamptz NOT NULL DEFAULT now(),
  updated_at    timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX treatment_records_appt_idx ON treatment_records(appointment_id);

CREATE TABLE xray_images (
  id            bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  patient_id    bigint NOT NULL REFERENCES patients(id) ON DELETE RESTRICT,
  appointment_id bigint,
  kind          text NOT NULL CHECK (kind IN ('periapical','bitewing','panoramic','cephalometric','cbct','other')),
  taken_at      timestamptz NOT NULL,
  storage_key   text NOT NULL UNIQUE,               -- object-store key; file bytes NOT in DB
  mime_type     text NOT NULL,
  size_bytes    bigint NOT NULL CHECK (size_bytes > 0),
  sha256        text NOT NULL,
  uploaded_by   bigint REFERENCES dentists(id),
  deleted_at    timestamptz,
  created_at    timestamptz NOT NULL DEFAULT now(),
  FOREIGN KEY (appointment_id, patient_id) REFERENCES appointments(id, patient_id) ON DELETE RESTRICT
);
CREATE INDEX xray_images_patient_idx ON xray_images(patient_id, taken_at DESC);
COMMIT;

-- ===== DOWN ===== (destroys all data; dev/rollback of first deploy only)
-- BEGIN;
-- DROP TABLE xray_images, treatment_records, appointments, procedures, patients,
--            dentist_branches, dentists, branches;
-- COMMIT;

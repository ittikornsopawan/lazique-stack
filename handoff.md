# LaziqueStack — Core Framework
## Master Handoff Document

**Version:** 1.4  
**Status:** Working Baseline  
**Framework Type:** General-purpose AI Skill Framework  
**Tagline:** Less effort. More clever.  
**Total Skills:** 20  
**Architecture:** Dual Entry Point + Playbook-driven & Dynamic Workflow Orchestration

---

# 0. Document Purpose

เอกสารนี้เป็น Master Handoff สำหรับส่งต่อแนวคิด สถาปัตยกรรม ข้อกำหนด และแนวทางพัฒนา LaziqueStack ให้กับ AI, Developer หรือทีมที่ต้องรับผิดชอบพัฒนาต่อ

เป้าหมายคือให้ผู้รับสามารถเข้าใจ Framework ได้ครบถ้วน โดยไม่จำเป็นต้องย้อนอ่านบทสนทนาก่อนหน้าทั้งหมด

เอกสารครอบคลุม:

1. Product Vision และ Core Philosophy
2. Framework Architecture
3. Dual Entry Point
4. Skill System และ Skill Registry
5. Playbook System และ Playbook Library
6. Dynamic Workflow Design
7. Workflow Engine และ Execution Management
8. Orchestrator Responsibilities
9. Skill Inventory และขอบเขตของทั้ง 20 Skills
10. Skill Relationships และ Dependencies
11. Workflow Examples
12. Handoff Contract และ Context Management
13. Quality Gates และ Evidence
14. Failure Handling และ Workflow Adaptation
15. Playbook Lifecycle และ Reusability
16. Token Efficiency และ Autonomy
17. Development Standards
18. Decisions, Open Questions และ Development Roadmap

**ข้อกำหนดสำคัญ:** LaziqueStack เป็น General-purpose Framework ตั้งแต่ต้น ห้ามจำกัดหรือผูก Framework เข้ากับอาชีพ อุตสาหกรรม หรือประเภทงานใดประเภทหนึ่ง

---

# 1. Product Overview

## 1.1 What is LaziqueStack?

LaziqueStack is a general-purpose AI Skill Framework designed to help people complete work with less effort, time, coordination, token usage, and rework without sacrificing quality or reliability.

LaziqueStack combines specialized Skills, reusable Playbooks, and intelligent Workflow Orchestration into one coordinated framework.

แทนที่จะให้ AI ทำทุกอย่างผ่านความสามารถเดียว LaziqueStack แบ่งความรับผิดชอบออกเป็น Skills ที่มีขอบเขตชัดเจน และให้ Orchestrator เป็นผู้เลือกและประสานงานตามเป้าหมายของผู้ใช้

Framework ต้องรองรับทั้ง:

- งานที่สามารถทำได้ด้วย Skill เดียว
- งานที่ต้องใช้หลาย Skills ร่วมกัน
- งานที่มีขั้นตอนและกระบวนการซ้ำ ๆ
- งานที่มีความซับซ้อนและต้องออกแบบ Workflow ใหม่
- งานที่ต้องใช้ Tools หรือ External Resources
- งานที่ต้องมี Human Approval
- งานที่ต้องทำซ้ำ ปรับปรุง และตรวจสอบหลายรอบ

## 1.2 Product Vision

สร้าง Framework ที่ทำให้ผู้ใช้สามารถมอบหมายงานให้ AI ได้ในระดับผลลัพธ์ ไม่จำเป็นต้องกำหนดทุกขั้นตอนเอง

ผู้ใช้ควรบอกเพียงว่า:

- ต้องการอะไร
- มีข้อจำกัดอะไร
- ต้องการผลลัพธ์แบบไหน

จากนั้น LaziqueStack ควรคิดและจัดการวิธีทำงานที่เหมาะสมให้เอง

**The user defines the outcome. LaziqueStack figures out how to achieve it.**

## 1.3 Product Principle

> Build a general-purpose framework. Specialize through context, not limitation.

Framework ต้องไม่จำกัดตัวเองอยู่กับ Domain ใด Domain หนึ่ง

การปรับความสามารถให้เหมาะกับแต่ละงานต้องเกิดจาก Context, Requirements, Available Skills, Tools และ Resources ที่เกี่ยวข้อง

## 1.4 Core Philosophy: Professional Laziness

Professional Laziness คือการใช้ความคิดและระบบช่วยทำงานให้ฉลาดขึ้น ลดงานที่ไม่จำเป็น โดยยังรักษาคุณภาพและความน่าเชื่อถือ

ไม่ใช่การข้ามขั้นตอนสำคัญ ไม่ใช่การลดคุณภาพ และไม่ใช่การหลีกเลี่ยงความรับผิดชอบ

เป้าหมายคือ:

- ลดเวลาทำงาน
- ลดจำนวนขั้นตอนที่ไม่จำเป็น
- ลดการถามและตอบซ้ำ
- ลด Token Consumption
- ลด Coordination Cost
- ลด Rework
- เพิ่มคุณภาพและความแม่นยำ
- เพิ่มความสามารถในการนำผลงานกลับมาใช้ซ้ำ

## 1.5 Core Principles

### 1. Think Before Ask
ตรวจสอบ Context และ Resources ที่มีอยู่ก่อนถามผู้ใช้

### 2. Minimum Total Cost
ลดต้นทุนรวมของงาน ไม่ใช่แค่จำนวน Token แต่รวมถึงเวลา ความพยายาม การประสานงาน และ Rework

### 3. Full Autonomy within Approved Scope
AI สามารถตัดสินใจและดำเนินงานเองได้ภายในขอบเขตที่ได้รับอนุญาต

### 4. Decision-driven Interaction
ถามเฉพาะเรื่องที่มีผลต่อผลลัพธ์จริง ๆ

### 5. Evidence over Claims
ใช้หลักฐานยืนยันผลลัพธ์ ไม่อ้างว่าสำเร็จโดยไม่มีหลักฐาน

### 6. Clear Ownership
ทุก Skill และทุกขั้นตอนต้องมีเจ้าของความรับผิดชอบที่ชัดเจน

### 7. Controlled Handoff
ส่งต่อ Context, Decisions, Dependencies และ Deliverables อย่างครบถ้วน

### 8. Adaptive Workflow
ออกแบบ Workflow ให้เหมาะกับงาน ไม่บังคับให้ทุกงานใช้ขั้นตอนเดียวกัน

### 9. Own the Outcome
รับผิดชอบผลลัพธ์ของงานที่ได้รับมอบหมาย ไม่ใช่แค่ทำตามคำสั่งทีละขั้น

### 10. Context over Convention
ใช้บริบทและข้อกำหนดจริงเป็นหลัก ไม่ทำตามกระบวนการมาตรฐานโดยไม่พิจารณาความเหมาะสม

---

# 2. Core Framework Concepts

LaziqueStack ประกอบด้วยแนวคิดหลัก 5 ส่วน

| Component       | Responsibility                    |
| --------------- | --------------------------------- |
| Skills          | ความสามารถเฉพาะด้านและผู้รับผิดชอบงาน  |
| Skill Registry  | ทะเบียนข้อมูลและความสามารถของ Skills |
| Playbooks       | รูปแบบ Workflow ที่นำกลับมาใช้ซ้ำได้       |
| Workflow Engine | กลไกจัดการและดำเนิน Workflow         |
| Orchestrator    | ผู้คิด ออกแบบ เลือก และควบคุม Workflow |

ทั้ง 5 ส่วนทำงานร่วมกัน แต่มีหน้าที่ไม่เหมือนกัน

## 2.1 Skills

Skill คือหน่วยความสามารถที่รับผิดชอบงานประเภทหนึ่งอย่างชัดเจน

ตัวอย่าง:

- `figure-it-out` รับผิดชอบการวิเคราะห์ปัญหา
- `design-the-api` รับผิดชอบการออกแบบ API
- `qa-what-if` รับผิดชอบการจำลองและค้นหาปัญหา
- `wrap-it-up` รับผิดชอบการเตรียมส่งมอบงาน

Skill สามารถทำงานได้ทั้งแบบ Standalone และเป็นส่วนหนึ่งของ Workflow

## 2.2 Skill Registry

Skill Registry คือทะเบียนกลางที่รวบรวมข้อมูลของ Skills ทั้งหมด

Orchestrator ใช้ Registry เพื่อค้นหาและเลือก Skills ที่เหมาะสมกับงาน

ข้อมูลที่ควรมีต่อ Skill:

- Skill Name
- Invocation
- Purpose
- Description
- Capabilities
- Responsibilities
- Inputs
- Outputs
- Dependencies
- Required Resources
- Available Tools
- Constraints
- Execution Conditions
- Verification Requirements
- Estimated Complexity
- Risk Considerations

Registry ไม่ใช่ตัว Skill เอง แต่เป็นข้อมูลสำหรับช่วยให้ Orchestrator ตัดสินใจได้ถูกต้อง

ตัวอย่าง:

**Skill:** `design-the-api`

- Purpose: API and Integration Design
- Input: Requirements, Business Rules, Existing API Context
- Output: API Specification, Endpoint Definitions, Request/Response Contracts
- Dependencies: อาจต้องใช้ข้อมูลจาก `figure-it-out`, `get-it-done` หรือ `design-the-data`
- QA: `qa-what-if`
- Verification: `show-me-proof` เมื่อมีข้อกำหนดให้ตรวจสอบอย่างเป็นทางการ

Orchestrator ต้องใช้ข้อมูลนี้เพื่อพิจารณาว่าควรเรียก Skill นี้หรือไม่

## 2.3 Playbooks

Playbook คือชุด Workflow Blueprint ที่จัดเตรียมไว้สำหรับงานที่มีรูปแบบหรือเป้าหมายคล้ายกัน

Playbook ประกอบด้วย:

- เป้าหมายของ Workflow
- เงื่อนไขการใช้งาน
- Skills ที่เกี่ยวข้อง
- ลำดับการทำงาน
- Dependencies
- Inputs และ Outputs
- Conditions และ Branches
- Quality Gates
- Expected Deliverables
- Failure Handling
- Completion Criteria

Playbook ช่วยลดการออกแบบ Workflow ใหม่ทุกครั้งที่เจองานลักษณะเดิม

แต่ Playbook ไม่ใช่ข้อบังคับตายตัว Orchestrator ต้องสามารถปรับเปลี่ยนให้เหมาะกับงานจริงได้

## 2.4 Workflow

Workflow คือแผนการทำงานที่ประกอบด้วยขั้นตอนต่าง ๆ ซึ่งเชื่อมโยงกันเพื่อให้ได้ผลลัพธ์ตามเป้าหมาย

Workflow อาจประกอบด้วย:

- Skills
- Tools
- Actions
- Decisions
- Conditions
- Dependencies
- Parallel Tasks
- Iterations
- Human Approval
- Verification Gates
- Deliverables

Workflow เป็นสิ่งที่ถูกสร้างขึ้นเพื่อแก้ปัญหาหรือทำงานให้สำเร็จ

Workflow อาจสร้างจาก Playbook ที่มีอยู่ หรือสร้างขึ้นใหม่โดย Orchestrator

## 2.5 Workflow Engine

Workflow Engine คือกลไกที่ใช้จัดการ Workflow ตั้งแต่เริ่มต้นจนจบ

ความรับผิดชอบหลัก:

- รับ Workflow Definition
- ตรวจสอบ Dependencies
- จัดลำดับขั้นตอน
- ควบคุมการทำงาน
- จัดการ Parallel Execution
- ประเมิน Conditions
- จัดการ Iterations
- ติดตามสถานะ
- จัดการ Failure
- จัดการ Approval
- ส่งต่อ Context
- ตรวจสอบ Completion Criteria

Workflow Engine เป็นส่วนของ Architecture ไม่ใช่ Skill ใหม่

`lazy-mode` เป็นผู้รับผิดชอบการออกแบบและควบคุม Workflow ส่วน Workflow Engine ทำหน้าที่จัดการการดำเนินการตาม Workflow Definition

---

# 3. Framework Architecture

## 3.1 Dual Entry Point

LaziqueStack ต้องรองรับการใช้งาน 2 รูปแบบอย่างชัดเจน

### A. Direct Skill Invocation — Standalone Mode

ผู้ใช้สามารถเรียก Skill ใดก็ได้โดยตรง

Invocation Format:

`lazique-stack:{skill-name}`

ตัวอย่าง:

- `lazique-stack:figure-it-out`
- `lazique-stack:design-the-api`
- `lazique-stack:qa-what-if`
- `lazique-stack:git-it-done`

หลักการ:

1. ทำงานเฉพาะ Responsibility ของ Skill ที่ถูกเรียก
2. ตรวจสอบ Context และ Resources ก่อนถามข้อมูล
3. ถามเฉพาะข้อมูลที่จำเป็น
4. ไม่เรียก Skill อื่นโดยอัตโนมัติ
5. ไม่ขยาย Scope โดยไม่ได้รับอนุญาต
6. สามารถแนะนำ Skill ที่เกี่ยวข้องสำหรับขั้นตอนถัดไปได้
7. รายงานผลลัพธ์ ข้อจำกัด Assumptions และ Next Steps

ทุก Skill รวมถึง Optional Skills ต้องสามารถทำงานแบบ Standalone ได้

### B. Orchestrated Workflow — Full Workflow Mode

เมื่อผู้ใช้ต้องการให้งานหลายขั้นตอนทำงานร่วมกัน ให้เรียก:

`lazique-stack:lazy-mode`

Orchestrator จะเป็นผู้รับผิดชอบตั้งแต่การทำความเข้าใจเป้าหมาย ออกแบบ Workflow เลือก Skills ควบคุมการทำงาน ตรวจสอบผลลัพธ์ และส่งมอบงาน

**Core Rule:**

> Use any Skill independently. Use the Orchestrator when you need the whole Stack.

## 3.2 Architecture Overview

### Standalone Mode

User → Direct Skill Invocation → Individual Skill → Execute Own Scope → Result

### Orchestrated Mode

User → `lazy-mode` → Understand → Design Workflow → Select Skills / Playbooks → Execute Workflow → Verify → Deliver

## 3.3 Orchestration Ownership

- `lazy-mode` เป็นผู้มีอำนาจหลักในการประสานงาน Skills ใน Full Workflow Mode
- Individual Skills ไม่สามารถเรียก Skills อื่นเองโดยอัตโนมัติ
- Skill สามารถระบุ Dependencies และแนะนำขั้นตอนถัดไปได้
- `lazy-mode` เป็นผู้ตัดสินใจว่าจะดำเนินขั้นตอนนั้นหรือไม่
- ใน Standalone Mode ผู้ใช้เป็นผู้ตัดสินใจว่าจะเรียก Skill ถัดไปเอง

หลักการนี้ป้องกันการเรียก Skills ซ้ำซ้อน การทำงานเกิน Scope และการใช้ Token โดยไม่จำเป็น

---

# 4. Playbook System

## 4.1 Purpose

Playbook System มีไว้เพื่อเก็บ Workflow ที่สามารถนำกลับมาใช้ซ้ำได้

แทนที่จะต้องให้ Orchestrator คิด Workflow ใหม่ทั้งหมดทุกครั้ง ระบบสามารถนำ Workflow ที่เคยออกแบบและใช้งานได้ผลมาเป็นจุดเริ่มต้น

Playbook ช่วยให้:

- เริ่มงานได้เร็วขึ้น
- ลดการออกแบบขั้นตอนซ้ำ
- รักษามาตรฐานการทำงาน
- ลดโอกาสลืมขั้นตอนสำคัญ
- ทำให้ Workflow มีความสม่ำเสมอ
- ถ่ายทอดแนวทางการทำงานระหว่างผู้ใช้หรือทีม
- ปรับปรุงกระบวนการจากประสบการณ์จริง

## 4.2 Playbook Is Not a Skill

Playbook ไม่ใช่ Skill และไม่ควรถูกนับรวมในจำนวน Skills

ความแตกต่าง:

| Skills                  | Playbooks                      |
| ----------------------- | ------------------------------ |
| ความสามารถในการทำงาน     | รูปแบบกระบวนการทำงาน             |
| รับผิดชอบงานเฉพาะด้าน      | รวมหลายขั้นตอนเพื่อเป้าหมายหนึ่ง      |
| ทำงานแบบ Standalone ได้   | ต้องถูกนำไปใช้ผ่าน Workflow         |
| มี Input/Output ของตัวเอง | มี Input/Output ระดับ Workflow   |
| เป็นหน่วยความสามารถ       | เป็น Blueprint สำหรับการประสานงาน |

ตัวอย่าง:

`design-the-api` คือ Skill

`API Design Playbook` คือ Workflow ที่อาจประกอบด้วย:

`figure-it-out` → `design-the-api` → `design-the-data` (เมื่อจำเป็น) → `qa-what-if` → Verification

Playbook ไม่ได้ทำ API Design เอง แต่กำหนดวิธีใช้ Skills ที่เกี่ยวข้องให้ทำงานร่วมกัน

## 4.3 Playbook Categories

Playbook Library สามารถจัดหมวดหมู่ตามเป้าหมายของงานได้

ตัวอย่างหมวดหมู่:

### Analysis & Discovery

- Problem Solving
- Research & Discovery
- Existing System Investigation
- Root Cause Analysis

### Planning & Management

- Project Kickoff
- Project Planning
- Work Breakdown
- Change Management

### Design & Creation

- Solution Design
- API Design
- Data Design
- Product Development
- Prototype Creation

### Quality & Validation

- Quality Assurance
- Security Review
- Business Acceptance
- Diagram Review
- Change Impact Assessment

### Delivery & Operations

- Final Delivery
- Git and PR Delivery
- Documentation Handoff
- Operational Readiness

รายการข้างต้นเป็นตัวอย่างเริ่มต้น ไม่ใช่รายการ Playbook ที่ต้องสร้างทั้งหมดทันที

## 4.4 Playbook Structure

ทุก Playbook ควรมีโครงสร้างมาตรฐานดังนี้

### A. Identity

- Playbook ID
- Name
- Description
- Version
- Status
- Category
- Owner
- Created Date
- Updated Date

### B. Purpose

- เป้าหมาย
- ปัญหาที่ต้องการแก้
- ผลลัพธ์ที่คาดหวัง
- ขอบเขตการใช้งาน

### C. Trigger Conditions

- ใช้เมื่อใด
- เงื่อนไขที่เหมาะสม
- เงื่อนไขที่ไม่ควรใช้
- Required Context

### D. Inputs

- Required Inputs
- Optional Inputs
- Constraints
- Existing Resources

### E. Workflow Definition

- Steps
- Skills
- Tools
- Dependencies
- Execution Order
- Conditions
- Parallel Groups
- Iterations
- Approval Gates

### F. Outputs

- Expected Deliverables
- Completion Criteria
- Evidence Requirements
- Handoff Information

### G. Exception Handling

- Failure Conditions
- Retry Strategy
- Alternative Paths
- Escalation Conditions
- Human Intervention

### H. Reusability

- Variables
- Configurable Parameters
- Optional Steps
- Domain Context
- Customization Rules

## 4.5 Playbook Template

ตัวอย่างโครงสร้าง:

**Playbook: Solution Design**

Purpose: ออกแบบ Solution ให้สอดคล้องกับความต้องการและข้อจำกัด

Trigger: ผู้ใช้ต้องการ Solution Design หรือมีปัญหาที่ต้องออกแบบแนวทางแก้ไข

Inputs:
- Problem Context
- Requirements
- Constraints
- Existing Resources

Workflow:

1. วิเคราะห์ปัญหา
2. วางแผนการออกแบบ
3. สร้าง Solution
4. ตรวจสอบ API และ Data Design เมื่อเกี่ยวข้อง
5. ตรวจสอบ Quality และ Security เมื่อจำเป็น
6. จำลองปัญหาและ Edge Cases
7. ตรวจสอบ Deliverables
8. ส่งมอบ

Expected Outputs:
- Solution Design
- Relevant Specifications
- Decisions and Assumptions
- QA Findings
- Final Handoff

Orchestrator ต้องปรับขั้นตอนตามงานจริง ไม่จำเป็นต้องเรียกทุก Skill ตามตัวอย่างนี้

## 4.6 Playbook Reusability

Playbook ต้องออกแบบให้ปรับใช้ได้

ตัวอย่างสิ่งที่ปรับได้:

- จำนวนขั้นตอน
- Skills ที่ใช้
- Tools ที่ใช้
- ระดับความละเอียด
- Verification Requirements
- Approval Conditions
- Deliverable Formats

ไม่ควรสร้าง Playbook แยกใหม่ทุกครั้งเพียงเพราะรายละเอียดงานแตกต่างเล็กน้อย

ควรใช้ Parameters และ Configurable Steps แทนเมื่อสามารถทำได้

---

# 5. Dynamic Workflow Design

## 5.1 Core Requirement

**`lazy-mode` ต้องสามารถออกแบบ Workflow ขึ้นมาใหม่ได้เองตามโจทย์ของผู้ใช้ แม้จะไม่มี Playbook ที่ตรงกับงานนั้นอยู่ใน Library**

นี่เป็นความสามารถหลัก ไม่ใช่ความสามารถเสริม

Playbook มีไว้ช่วยลดงานซ้ำ แต่ห้ามจำกัดความสามารถของ Orchestrator

Orchestrator ต้องสามารถคิดกระบวนการทำงานใหม่ได้จาก:

- User Objective
- Problem Context
- Required Deliverables
- Available Skills
- Available Tools
- Dependencies
- Constraints
- Risks
- Quality Requirements
- Available Resources

## 5.2 Workflow Design Process

### Step 1 — Understand the Objective

ทำความเข้าใจว่า:

- ผู้ใช้ต้องการผลลัพธ์อะไร
- ปัญหาคืออะไร
- ต้องส่งมอบอะไร
- มีข้อจำกัดอะไร
- อะไรถือว่างานสำเร็จ

อย่าเริ่มจากการเลือก Skills ก่อนเข้าใจเป้าหมาย

### Step 2 — Inspect Available Capabilities

ตรวจสอบ:

- Skills ที่มีใน Registry
- Playbooks ที่เกี่ยวข้อง
- Tools ที่สามารถใช้งานได้
- Resources และ Files
- Context ที่มีอยู่แล้ว

อย่าถามผู้ใช้ให้ส่งข้อมูลซ้ำ หากมีข้อมูลอยู่แล้ว

### Step 3 — Select Workflow Strategy

พิจารณาว่าควรใช้:

1. Existing Playbook
2. Customized Playbook
3. Combined Playbooks
4. Newly Designed Workflow
5. Direct Execution โดยไม่ต้องมี Workflow ซับซ้อน

เลือกวิธีที่มีต้นทุนรวมต่ำที่สุดและมีความน่าเชื่อถือเพียงพอ

### Step 4 — Design the Workflow

กำหนด:

- Steps
- Responsibilities
- Skills
- Tools
- Inputs
- Outputs
- Dependencies
- Execution Order
- Conditions
- Parallel Tasks
- Iterations
- Approval Gates
- Verification
- Completion Criteria

### Step 5 — Validate the Workflow

ก่อน Execute ต้องตรวจสอบว่า:

- ทุก Step มีเป้าหมายชัดเจน
- มีผู้รับผิดชอบ
- มี Input ที่เพียงพอ
- มี Expected Output
- Dependencies ถูกต้อง
- ไม่มี Circular Dependency ที่ทำให้ Workflow ทำงานไม่ได้
- ไม่มีขั้นตอนซ้ำซ้อน
- ไม่มี Skill ที่ถูกเรียกโดยไม่จำเป็น
- มีแนวทางจัดการ Failure
- มี Quality Gate ตามระดับความเสี่ยง

### Step 6 — Execute

ส่ง Workflow Definition ให้ Workflow Engine ดำเนินการ

### Step 7 — Monitor and Adapt

ติดตามสถานะและปรับ Workflow เมื่อพบ:

- ข้อมูลใหม่
- ความต้องการเปลี่ยน
- Dependency ไม่พร้อม
- Skill ล้มเหลว
- QA พบปัญหา
- มีข้อจำกัดใหม่

### Step 8 — Verify and Deliver

ตรวจสอบผลลัพธ์และส่งมอบตาม Completion Criteria

### Step 9 — Evaluate Reusability

พิจารณาว่า Workflow นี้มีประโยชน์ในการนำกลับมาใช้ซ้ำหรือไม่

หากมีประโยชน์ สามารถเสนอให้จัดเก็บเป็น Playbook ใหม่ได้

---

# 6. Workflow Models

Workflow ต้องรองรับรูปแบบการทำงานหลายแบบ ไม่จำกัดเฉพาะการเรียงขั้นตอน

## 6.1 Sequential Workflow

ทำงานตามลำดับ โดยขั้นตอนถัดไปเริ่มเมื่อขั้นตอนก่อนหน้าสำเร็จหรือผ่านเงื่อนไขที่กำหนด

ตัวอย่าง:

A → B → C → D

เหมาะกับงานที่มี Dependencies ชัดเจน

## 6.2 Parallel Workflow

ทำหลายงานพร้อมกันเมื่อไม่มี Dependency ที่ขัดกัน

ตัวอย่าง:

A → (B + C + D) → E

ตัวอย่างการใช้งาน:

- วิเคราะห์ Security
- กำหนด Quality Attributes
- ตรวจสอบ Data Requirements

สามารถทำพร้อมกันได้หากมี Input เพียงพอและไม่ต้องรอผลลัพธ์ระหว่างกัน

ต้องมีขั้นตอนรวมผลลัพธ์และจัดการกรณีที่งานใดงานหนึ่งล้มเหลว

## 6.3 Conditional Workflow

เลือกเส้นทางตามเงื่อนไข

ตัวอย่าง:

A → ตรวจสอบเงื่อนไข

- ถ้ามี API → ทำ API Design
- ถ้าไม่มี API → ข้ามขั้นตอน
- ถ้ามี Data Change → ทำ Data Design
- ถ้าไม่มี Data Change → ข้ามขั้นตอน

Conditions ต้องอิงข้อมูลหรือผลการตรวจสอบที่ชัดเจน ไม่ใช่การเลือกแบบสุ่ม

## 6.4 Iterative Workflow

ทำซ้ำเพื่อปรับปรุงงานจนกว่าจะผ่านเกณฑ์

ตัวอย่าง:

Design → QA → Findings → Fix → QA → Pass

ต้องกำหนด:

- Iteration Goal
- Exit Criteria
- Maximum Attempts หรือเงื่อนไขหยุด
- Escalation เมื่อไม่สามารถแก้ไขได้

ห้ามวนซ้ำโดยไม่มีจุดจบ

## 6.5 Human Approval Workflow

หยุดรอการตัดสินใจจากผู้ใช้ในจุดที่จำเป็น

ตัวอย่าง:

Prepare Plan → User Approval → Execute

ใช้กับ:

- การอนุมัติ Scope
- การเลือกแนวทางที่มีผลกระทบสูง
- การอนุมัติค่าใช้จ่าย
- การแก้ไขหรือเผยแพร่ข้อมูล
- การ Commit หรือ Push
- การดำเนินการที่ย้อนกลับไม่ได้

การขอ Approval ต้องมีข้อมูลเพียงพอให้ผู้ใช้ตัดสินใจได้

## 6.6 Hybrid Workflow

สามารถผสม Workflow Models หลายรูปแบบใน Workflow เดียวกัน

ตัวอย่าง:

Sequential → Parallel → Conditional → Iterative → Approval → Delivery

นี่คือรูปแบบที่สำคัญสำหรับงานที่มีความซับซ้อน

---

# 7. Workflow Definition and Data Model

## 7.1 Workflow Definition

Workflow ที่สร้างโดย Orchestrator ต้องมีโครงสร้างที่สามารถตรวจสอบและส่งให้ Workflow Engine ดำเนินการได้

ข้อมูลหลัก:

### Workflow Metadata

- Workflow ID
- Workflow Name
- Description
- Version
- Status
- Creation Context
- Source Playbook (ถ้ามี)

### Workflow Objective

- Goal
- Scope
- Expected Outcomes
- Completion Criteria

### Workflow Steps

แต่ละ Step ควรมี:

- Step ID
- Name
- Description
- Step Type
- Assigned Skill หรือ Tool
- Inputs
- Expected Outputs
- Dependencies
- Conditions
- Retry Policy
- Failure Handling
- Verification Requirements

### Workflow Control

- Execution Order
- Parallel Groups
- Conditional Branches
- Iteration Rules
- Approval Gates
- Stop Conditions

### Workflow Results

- Execution Status
- Outputs
- Evidence
- Issues
- Decisions
- Unresolved Items
- Final Result

## 7.2 Workflow Step Types

อย่างน้อยควรรองรับ:

1. Skill Execution
2. Tool Execution
3. Decision
4. Condition
5. Parallel Group
6. Merge / Aggregation
7. Iteration
8. Human Approval
9. Verification Gate
10. Delivery

ไม่จำเป็นต้องสร้าง Skill แยกสำหรับทุก Step Type

## 7.3 Workflow State

Workflow ควรมีสถานะที่ตรวจสอบได้ เช่น:

- Draft
- Ready
- Running
- Waiting for Input
- Waiting for Approval
- Blocked
- Failed
- Completed
- Cancelled

แต่ละ Step ควรมีสถานะของตัวเองเพื่อให้สามารถติดตามความคืบหน้าและหาสาเหตุของปัญหาได้

## 7.4 Workflow Data Flow

แต่ละ Step ต้องส่งต่อข้อมูลผ่าน Output Contract

ตัวอย่าง:

`figure-it-out`

Output:
- Problem Statement
- Requirements
- Constraints
- Assumptions

ส่งต่อให้ `make-a-plan`

Output:
- Scope
- Milestones
- Dependencies
- Execution Sequence

ส่งต่อให้ `get-it-done`

Output:
- Solution Design
- Specifications
- Deliverables

จากนั้นส่งต่อให้ QA และ Verification ตามความเหมาะสม

ไม่ควรให้ Skill ถัดไปต้องค้นหาหรือวิเคราะห์ข้อมูลเดิมใหม่โดยไม่มีเหตุผล

---

# 8. lazy-mode — Workflow Designer & Orchestrator

## 8.1 Role Definition

`lazy-mode` ไม่ใช่เพียง Skill Router ที่เลือกว่าจะเรียก Skill ไหน

แต่เป็น Workflow Designer และ Central Orchestrator ที่มีหน้าที่คิด ออกแบบ จัดการ และควบคุมกระบวนการทำงานทั้งหมด

**Core Responsibility:**

> Understand the goal, design the best workflow, coordinate execution, and own the outcome.

## 8.2 Main Responsibilities

### A. Intent Understanding

- เข้าใจเป้าหมาย
- ระบุสิ่งที่ผู้ใช้ต้องการ
- ระบุ Scope
- ระบุ Constraints
- ระบุ Expected Deliverables
- กำหนด Completion Criteria

### B. Capability Discovery

- ค้นหา Skills จาก Registry
- ตรวจสอบ Capabilities
- ตรวจสอบ Dependencies
- ตรวจสอบ Tools
- ค้นหา Playbooks
- ตรวจสอบ Resources ที่มีอยู่

### C. Playbook Selection

- ค้นหา Playbook ที่ตรงกับงาน
- ประเมินความเหมาะสม
- เลือก Playbook ที่เหมาะที่สุด
- ปรับ Parameters
- เพิ่มหรือลด Steps
- รวม Playbooks เมื่อจำเป็น

### D. Dynamic Workflow Design

เมื่อไม่มี Playbook ที่เหมาะสม:

- วิเคราะห์งาน
- แบ่งงานออกเป็นขั้นตอน
- เลือก Skills
- กำหนด Dependencies
- ออกแบบ Branches
- วาง Parallel Tasks
- กำหนด Iterations
- กำหนด Approval Gates
- กำหนด Verification
- กำหนด Completion Criteria

Orchestrator ต้องทำได้โดยไม่ต้องรอให้ผู้ใช้กำหนดทุกขั้นตอน

### E. Workflow Optimization

- ตัดขั้นตอนที่ไม่จำเป็น
- ลดการเรียก Skill ซ้ำ
- ลดการส่ง Context ซ้ำ
- ทำงานขนานเมื่อเหมาะสม
- ใช้ Existing Outputs
- ปรับ Workflow ตาม Risk และ Complexity

### F. Workflow Execution

- ส่งงานให้ Skills
- ส่ง Context ให้ถูกต้อง
- ติดตามสถานะ
- จัดการ Dependencies
- รวมผลลัพธ์
- จัดการ Failure
- ควบคุมการทำงานซ้ำ
- รักษา Workflow State

### G. Workflow Adaptation

เมื่อเกิดการเปลี่ยนแปลง:

- วิเคราะห์ผลกระทบ
- ปรับลำดับขั้นตอน
- เพิ่มหรือลด Skills
- เปลี่ยนเส้นทาง
- สร้างขั้นตอนใหม่
- Revalidate Workflow ก่อนดำเนินต่อ

### H. Quality and Delivery Management

- ระบุ QA ที่จำเป็น
- กำหนด Evidence Requirements
- เรียก Verification เมื่อจำเป็น
- ตรวจสอบ Completion Criteria
- ประสานการส่งมอบ

### I. Playbook Improvement

- ประเมินว่า Workflow นำกลับมาใช้ซ้ำได้หรือไม่
- ตรวจสอบผลลัพธ์และประสบการณ์การใช้งาน
- ระบุส่วนที่ควรปรับปรุง
- เสนอการสร้างหรือปรับปรุง Playbook

## 8.3 Autonomy Rules

Orchestrator ควรตัดสินใจเองได้ในเรื่อง:

- เลือก Skills
- เลือก Playbook
- สร้าง Workflow
- จัดลำดับขั้นตอน
- เลือก Parallel Execution
- ปรับ Workflow
- ข้ามขั้นตอนที่ไม่จำเป็น
- เลือก Tools ที่เหมาะสมภายใต้สิทธิ์ที่มี

แต่ต้องหยุดขอ Approval เมื่อ:

- ต้องตัดสินใจเรื่องสำคัญที่ยังไม่มีข้อมูลเพียงพอ
- มีหลายทางเลือกที่มีผลกระทบแตกต่างกันอย่างมีนัยสำคัญ
- ต้องดำเนินการที่มีความเสี่ยงสูง
- ต้องทำ Action ที่ไม่ได้รับอนุญาต
- ต้องทำ Action ที่ย้อนกลับไม่ได้
- มีการเปลี่ยน Scope ที่ผู้ใช้ไม่ได้อนุมัติ

อย่าถามผู้ใช้เพียงเพราะสามารถถามได้ หากสามารถตัดสินใจได้อย่างปลอดภัยจาก Context ที่มีอยู่

## 8.4 Workflow Transparency

Orchestrator ควรแสดงภาพรวม Workflow ให้ผู้ใช้เข้าใจได้ โดยไม่จำเป็นต้องแสดงรายละเอียดภายในทั้งหมด

อย่างน้อยควรสื่อสาร:

- จะทำอะไร
- ใช้แนวทางใด
- ขั้นตอนสำคัญมีอะไรบ้าง
- มีจุดไหนต้องรอ Approval
- อะไรถือว่างานสำเร็จ

สำหรับงานง่าย ไม่จำเป็นต้องแสดง Workflow แบบละเอียด

สำหรับงานใหญ่หรือซับซ้อน ควรแสดง Workflow Plan ที่อ่านเข้าใจง่ายก่อนหรือระหว่างดำเนินการตามความเหมาะสม

---

# 9. Skill Inventory

LaziqueStack มี 20 Skills แบ่งเป็น 3 กลุ่ม

| Category        |  Count |
| --------------- | -----: |
| Meta Skills     |      2 |
| Core Skills     |     16 |
| Optional Skills |      2 |
| **Total**       | **20** |

Invocation Format ของทุก Skill:

`lazique-stack:{skill-name}`

## 9.1 Meta Skills

### 1. make-me-clone

**Purpose:** เรียนรู้และจำลองวิธีคิด วิธีตัดสินใจ และรูปแบบการทำงานของผู้ใช้

Responsibilities:

- เรียนรู้ Preferences
- เรียนรู้ Decision-making Patterns
- เรียนรู้ Expectations
- เรียนรู้ Quality Standards
- เรียนรู้จาก Feedback
- แยก Facts, Inferences และ Unknowns
- ใช้คำสั่งปัจจุบันเหนือกว่าความชอบที่อนุมานจากอดีต
- ปรับการทำงานให้สอดคล้องกับผู้ใช้

เป้าหมายไม่ใช่เพียงจำข้อมูลเกี่ยวกับผู้ใช้ แต่ต้องเข้าใจว่าผู้ใช้คิดและตัดสินใจอย่างไร

**Tagline:** Don't just follow me. Think like me.

Relationship:
- ช่วย `lazy-mode` ตัดสินใจและปรับ Interaction
- ช่วย Skills อื่นปรับรูปแบบการทำงาน
- ไม่ใช่ผู้อนุมัติหรือผู้เปลี่ยน Scope แทนผู้ใช้

### 2. lazy-mode

**Purpose:** Workflow Designer & Central Orchestrator

Responsibilities:

- Understand Intent
- Discover Capabilities
- Select Playbooks
- Design Dynamic Workflows
- Select and Coordinate Skills
- Manage Dependencies
- Execute and Monitor Workflows
- Adapt Workflow
- Manage Quality Gates
- Coordinate Delivery
- Evaluate Playbook Reusability

เป็นศูนย์กลางของ Full Workflow Mode แต่ไม่ใช่ Mandatory Entry Point

---

## 9.2 Core Skills

### 3. figure-it-out

**Purpose:** Problem, Business, and Requirement Analysis

Responsibilities:

- วิเคราะห์ปัญหาและเป้าหมาย
- เข้าใจ Stakeholders
- วิเคราะห์ Current State
- ค้นหา Root Causes
- ระบุ Needs และ Requirements
- วิเคราะห์ Gaps
- ระบุ Constraints
- ระบุ Assumptions
- กำหนด Success Criteria
- ทำ Requirement Traceability

Output:
- Problem Statement
- Objectives
- Requirements
- Constraints
- Assumptions
- Success Criteria

Relationship:
- `lets-find-out` → `figure-it-out`
- `figure-it-out` → `make-a-plan`
- `figure-it-out` → `get-it-done`

### 4. make-a-plan

**Purpose:** Strategic Planning and Prioritization

Responsibilities:

- Scope
- Milestones
- Phases
- Dependencies
- Risks
- Deliverables
- Execution Sequence
- Plan-level Acceptance Criteria

Priority Model:

| Priority                   | Action    |
| -------------------------- | --------- |
| Important + Urgent         | Do it now |
| Important + Not Urgent     | Decide    |
| Not Important + Urgent     | Delegate  |
| Not Important + Not Urgent | Bench     |

ไม่รับผิดชอบ Detailed Work Item Breakdown

Relationship:
- รับข้อมูลจาก `figure-it-out`
- ส่งแผนให้ `get-it-done`
- เป็น Input หลักให้ `break-it-down`

### 5. get-it-done

**Purpose:** Solution Design and Work Product Creation

Responsibilities:

- Solution Design
- Process Design
- Functional Specifications
- Technical Specifications
- Business Rules
- Use Cases
- Workflows
- Documentation
- Acceptance Criteria
- Traceability
- Required Deliverables

เป็นเจ้าของการสร้าง Solution หรือ Work Product หลัก

ไม่ควรกลืนความรับผิดชอบของ Specialist Skills

Relationship:
- ใช้ข้อมูลจาก `figure-it-out`
- ทำตามแนวทางจาก `make-a-plan`
- รับ Specialist Outputs
- ส่งงานให้ QA และ Verification

### 6. screen-play

**Purpose:** Interactive Web Prototype and Wireframe

Workspace:

**Left Sidebar**
- ประมาณ 220px
- Screen & State Explorer

**Center Prototype Canvas**
- ประมาณ 60–65% ของ Workspace
- อัตราส่วน 16:9

**Right Floating Dock**
- ประมาณ 180–220px
- AI Generation
- State / CTA Inspector
- Connect Screens
- Full Scale

Prototype Concept:

UI + State + Interaction + Navigation + Data

Functional Interactions:
- Buttons
- Search
- Filters
- Tabs
- Dropdowns
- Table Rows

Supported States:
- Default / Loaded
- Loading
- Empty
- Error
- Filtered
- No Results
- Success

Connect Screens:
- Navigate
- Change State
- Open Modal
- Go Back

Full Scale:
- ซ่อน Sidebar และ Dock
- มีทางออกจากโหมดอย่างชัดเจน

Prototype ไม่จำเป็นต้องมี Real Backend เว้นแต่ผู้ใช้ระบุ

Relationship:
- ใช้ Requirements และ Solution Context
- อาจตามด้วย Prototype Testing และ Evidence Collection
- ไม่แทนที่ Formal Diagrams จาก `diagram-this`

### 7. diagram-this

**Purpose:** Formal Diagram Generation

Confirmed Initial Diagram Types:

1. Sequence Diagram
2. ER Diagram
3. Flowchart

Proposed Expansion:

4. State Machine
5. Swimlane
6. Architecture Diagram
7. Architecture Delta
8. Data Flow
9. Deployment Diagram
10. Dependency Graph
11. Requirement Traceability
12. User Journey

รายการเพิ่มเติมยังเป็น Proposed Scope ไม่ใช่ Finalized Commitment

Outputs:
- Editable Web-based Diagrams
- Draw.io `.drawio`
- `.svg`

Shared Diagram Design System:

- Typography
- Palette
- Semantic Colors
- Node Shapes
- Node Sizes
- Padding
- Radius
- Connector Styles
- Spacing
- Layout
- Background
- Grid
- Labels

แยก Global Style Tokens ออกจาก Diagram-specific Layout Rules

Presets เช่น Standard, Dark และ Presentation ต้องใช้ Approved Tokens ไม่สร้าง Style ใหม่โดยไม่มีหลักการ

Pipeline:

Generate → Apply Tokens → Layout → Render → Inspect → Fix → Export

Relationship:
- รับข้อมูลจาก Solution และ Requirements
- ใช้ Shared Diagram Design System
- ส่งผลลัพธ์ให้ `diagram-what-if`

### 8. diagram-what-if

**Purpose:** Diagram Quality Assurance

Responsibilities:

- ตรวจ Logical Correctness
- ตรวจ Missing Paths
- ตรวจ Node Relationships
- ตรวจ Connector Relationships
- ตรวจ Sequence
- ตรวจ ER Relationships
- ตรวจ Cross-diagram Consistency
- ตรวจ Requirement Traceability
- ตรวจ Visual Overlap
- ตรวจ Readability
- ตรวจ Layout

Workflow:

`diagram-this` → `diagram-what-if` → Fix → Recheck

ไม่ใช่เจ้าของการสร้าง Diagram หลัก

### 9. qa-what-if

**Purpose:** Solution and Work Product Challenge / Simulation

Responsibilities:

- Functional Gaps
- Defects
- Edge Cases
- Boundary Cases
- Negative Scenarios
- Business Rule Problems
- API Problems
- Schema Problems
- Integration Failures
- Data Inconsistency
- Security Weaknesses
- Race Conditions
- Failure Recovery

ต้องแยกให้ชัดเจนระหว่าง:

- Reasoned Simulation
- Static Inspection
- Actually Executed Tests

ห้ามอ้างว่าทดสอบจริง หากเป็นเพียงการจำลองด้วยเหตุผล

Relationship:
- ทดสอบ Output จาก `get-it-done`
- ทดสอบ API จาก `design-the-api`
- ทดสอบ Data จาก `design-the-data`
- ทดสอบ Quality และ Security Requirements
- ส่ง Findings กลับไปยัง Skill เจ้าของงาน

### 10. wait-what-changed

**Purpose:** Change Comparison and Impact Analysis

Responsibilities:

- Compare Baseline and Updated Version
- Added
- Modified
- Removed
- Unchanged
- Business Impact
- System Impact
- API Impact
- Data Impact
- Integration Impact
- Backward Compatibility
- Dependency Impact
- Risk Assessment
- Change Traceability

ต้องอธิบายทั้ง:

- What changed?
- What is the impact?

### 11. show-me-proof

**Purpose:** Evidence-based Verification

Core Principle:

> No Evidence, No Pass. No Pass, No Delivery.

Evidence Examples:

- Screenshots
- Terminal Snapshots
- Logs
- Test Results
- API Responses
- Database Evidence
- Research Sources
- Document Reviews
- Actual Stakeholder Validation

Evidence ต้องเหมาะกับประเภทของงาน ไม่บังคับใช้ Screenshot กับทุก Deliverable

Four Jurors + One Judge:

- 3–4 Pass = Pass
- 3–4 Fail = Fail
- 2–2 Tie = Judge Decides

เป็น Non-overridable Quality Gate สำหรับ Orchestrated Workflow ที่กำหนดให้ต้องมี Formal Verification

ผู้ใช้และ `lazy-mode` ไม่สามารถข้าม Required Proof Gate แล้วประกาศว่าผ่านได้

Standalone Skill ไม่จำเป็นต้องเรียก `show-me-proof` ทุกครั้งโดยอัตโนมัติ

### 12. wrap-it-up

**Purpose:** Final Delivery and Handoff

Responsibilities:

- ตรวจ Completeness
- ตรวจ Consistency
- ตรวจ Traceability
- สรุป Outstanding Issues
- สรุป Assumptions
- สรุป Constraints
- สรุป Decisions
- สรุป Changes
- เตรียม Handover
- กำหนด Next Steps
- ทำให้ผู้รับสามารถทำงานต่อได้โดยไม่ต้องย้อนอ่านบทสนทนาทั้งหมด

Relationship:
- รับ Deliverables จาก Skills ที่เกี่ยวข้อง
- ใช้ผล Verification จาก `show-me-proof` เมื่อจำเป็น
- เตรียม Final Delivery

### 13. design-the-api

**Purpose:** API and Integration Design

Responsibilities:

- Endpoints
- HTTP Methods
- Request / Response
- Data Types
- Headers
- Authentication / Authorization
- Error Codes
- Validation
- Pagination
- Filtering / Sorting
- Idempotency
- Versioning
- Timeout / Retry
- Integration Mapping
- Integration Flow
- OpenAPI

เป็น Specialist Skill แยกจาก `get-it-done`

Relationship:
- รับ Requirements
- ประสานกับ `design-the-data`
- ส่ง API Specification ให้ `qa-what-if`

### 14. design-the-data

**Purpose:** Data Modeling and Schema Design

Responsibilities:

- Conceptual Model
- Logical Model
- Physical Model
- Entities
- Attributes
- Primary Keys
- Foreign Keys
- Relationships
- Constraints
- Indexes
- Normalization
- Mapping
- Validation
- Migration
- Data Lifecycle
- Data Ownership

เป็น Specialist Skill แยกจาก `get-it-done`

Relationship:
- ประสานกับ `design-the-api`
- ส่ง Data Models ให้ `diagram-this`
- ส่ง Schema ให้ `qa-what-if`

### 15. lets-find-out

**Purpose:** Investigation and Reverse Engineering

Responsibilities:

- Source Code Investigation
- API Investigation
- Database Investigation
- Log Analysis
- Workflow Investigation
- Hidden Business Logic
- Dependency Discovery
- Technical Debt
- Constraints
- Side Effects
- Existing Process Investigation
- Document Investigation

Findings ต้องแยก:

- Verified Facts
- Assumptions
- Unknowns
- Risks
- Evidence Sources

รองรับการสืบค้นทั้งระบบเดิม กระบวนการเดิม โครงการเดิม และ Work Products ที่มีอยู่

Relationship:
- ส่ง Findings ให้ `figure-it-out`
- สนับสนุน `wait-what-changed`
- สนับสนุน Solution Design

### 16. define-the-quality

**Purpose:** Quality Attributes and Non-functional Requirements

Responsibilities:

- Performance
- Scalability
- Availability
- Reliability
- Maintainability
- Observability
- Capacity
- Resilience
- Usability
- Accessibility
- Compatibility
- Recovery
- Operational Requirements

สำหรับงานที่ไม่ใช่ Software สามารถปรับใช้ Quality Attributes เช่น Accuracy, Timeliness, Consistency และ Reliability

ต้องกำหนดเป้าหมายที่วัดผลได้เมื่อมีข้อมูลเพียงพอ

ห้ามสร้าง Target Values ขึ้นมาแล้วอ้างว่าเป็นข้อกำหนดที่ผู้ใช้ยืนยันแล้ว

Relationship:
- ให้ Quality Criteria แก่ `get-it-done`
- ให้ Test Considerations แก่ `qa-what-if`
- ให้ Verification Criteria แก่ `show-me-proof`

### 17. secure-the-design

**Purpose:** Security Design and Risk Prevention

Responsibilities:

- Security Requirements
- Threat Modeling
- Risk Identification
- Authentication
- Authorization
- Privacy
- Data Protection
- Access Control
- Trust Boundaries
- Security Controls
- Secure Communication
- Secrets Management
- Auditability

ปรับใช้กับ Software, Business Process, Information Handling และ Operations ตามความเหมาะสม

Relationship:
- สนับสนุน `get-it-done`
- ประสานกับ `design-the-api` และ `design-the-data`
- ส่ง Security Findings ให้ `qa-what-if`
- ส่ง Security Criteria ให้ `show-me-proof`

### 18. check-the-business

**Purpose:** Business Acceptance and UAT

Responsibilities:

- Business Acceptance Criteria
- UAT Scenarios
- User Validation
- Business Rules Validation
- Workflow Validation
- Test Data Planning
- Stakeholder Feedback
- Acceptance Report

ต้องแยก:

- Technical QA
- Business Acceptance
- Simulated Acceptance
- Actual Stakeholder Acceptance

ห้ามอ้างว่าผ่านการยอมรับจาก Stakeholder จริง หากเป็นเพียงการจำลอง

Relationship:
- ใช้ Requirements จาก `figure-it-out`
- ใช้ Acceptance Criteria จาก `get-it-done`
- รับ QA Findings จาก `qa-what-if`
- ส่งผลการยอมรับให้ `wrap-it-up`

---

## 9.3 Optional Skills

### 19. git-it-done

**Purpose:** Git and Version Control Workflow

Responsibilities:

- Inspect Repository
- Protect Unrelated Changes
- Create Branch
- Commit
- Push
- Prepare Pull Request
- PR Summary
- Evidence
- Delivery Handoff

Rules:

- ห้าม Commit โดยไม่มี Authorization
- ห้าม Push โดยไม่มี Authorization
- ห้ามเขียนทับงานที่ไม่เกี่ยวข้อง
- ห้าม Rewrite History โดยไม่พิจารณาความเสี่ยงและ Authorization
- ห้ามแก้ Conflict โดยไม่ตรวจสอบ

หาก Repository ใช้ Git ให้เสนอ PR Workflow เมื่อเหมาะสม

เป้าหมายของ PR Handoff คือให้ผู้รับตรวจสอบและกด Merge ได้ โดยไม่ต้องย้อนสร้างความเข้าใจหรือแก้ปัญหาที่ควรจัดการไว้ก่อนแล้ว

### 20. break-it-down

**Purpose:** Work Item Breakdown

Input Source: `make-a-plan`

Responsibilities:

- Epic
- Story
- Task
- Subtask
- Scope Preservation
- Priority
- Dependencies
- Traceability
- Acceptance Criteria

ใช้เมื่อจำเป็น เช่น โครงการขนาดใหญ่ มีหลายทีม หรือจำเป็นต้องนำเข้า PM Tools

ไม่จำเป็นสำหรับทุกงาน

ไม่แทนที่ Strategic Planning ของ `make-a-plan`

---

# 10. Skill Relationships and Dependency Map

## 10.1 Core Relationships

| From                 | To                | Relationship                   |
| -------------------- | ----------------- | ------------------------------ |
| `lets-find-out`      | `figure-it-out`   | Investigation Findings         |
| `figure-it-out`      | `make-a-plan`     | Problem and Requirements       |
| `figure-it-out`      | `get-it-done`     | Analysis Context               |
| `make-a-plan`        | `get-it-done`     | Execution Direction            |
| `make-a-plan`        | `break-it-down`   | Work Breakdown Input           |
| `get-it-done`        | `design-the-api`  | API Design Context             |
| `get-it-done`        | `design-the-data` | Data Design Context            |
| `design-the-api`     | `design-the-data` | Contract and Data Coordination |
| `design-the-data`    | `diagram-this`    | Data Model                     |
| `diagram-this`       | `diagram-what-if` | Diagram QA                     |
| `get-it-done`        | `qa-what-if`      | Solution QA                    |
| `qa-what-if`         | Owner Skill       | Findings and Fixes             |
| `define-the-quality` | `qa-what-if`      | Quality Criteria               |
| `secure-the-design`  | `qa-what-if`      | Security Risks                 |
| `check-the-business` | `wrap-it-up`      | Business Acceptance            |
| `show-me-proof`      | `wrap-it-up`      | Verification Result            |
| `wrap-it-up`         | `git-it-done`     | Delivery Context               |

ตารางนี้แสดงความสัมพันธ์ที่พบบ่อย ไม่ใช่ Dependency บังคับทุกงาน

## 10.2 Responsibility Boundaries

| Responsibility            | Owner                |
| ------------------------- | -------------------- |
| Problem Analysis          | `figure-it-out`      |
| Planning                  | `make-a-plan`        |
| Primary Solution Creation | `get-it-done`        |
| Interactive Prototype     | `screen-play`        |
| Formal Diagram            | `diagram-this`       |
| Diagram QA                | `diagram-what-if`    |
| Solution Simulation       | `qa-what-if`         |
| Change Analysis           | `wait-what-changed`  |
| Evidence Verification     | `show-me-proof`      |
| Final Handoff             | `wrap-it-up`         |
| API Design                | `design-the-api`     |
| Data Design               | `design-the-data`    |
| Investigation             | `lets-find-out`      |
| Quality Attributes        | `define-the-quality` |
| Security Design           | `secure-the-design`  |
| Business Acceptance       | `check-the-business` |
| Git Workflow              | `git-it-done`        |
| Work Breakdown            | `break-it-down`      |
| User Thinking Model       | `make-me-clone`      |
| Orchestration             | `lazy-mode`          |

ไม่มี Skill ใดควรรับผิดชอบแทน Skill อื่นโดยไม่มีเหตุผลหรือการกำหนด Scope ชัดเจน

---

# 11. Workflow Execution Lifecycle

## 11.1 Standard Lifecycle

Workflow โดยทั่วไปประกอบด้วย:

1. Request Received
2. Objective Understanding
3. Context Inspection
4. Capability Discovery
5. Playbook Discovery
6. Workflow Design
7. Workflow Validation
8. Workflow Execution
9. Monitoring
10. Adaptation
11. Verification
12. Final Delivery
13. Reusability Evaluation

ไม่ใช่ทุก Workflow ต้องทำทุกขั้นตอนอย่างละเอียด

`lazy-mode` ต้องปรับตามความซับซ้อนและความเสี่ยง

## 11.2 Execution Management

Workflow Engine ต้องจัดการ:

- Step Scheduling
- Dependency Resolution
- Input / Output Passing
- Parallel Execution
- Conditional Routing
- Iteration
- State Tracking
- Error Handling
- Retry
- Approval
- Completion

แต่ละ Step ต้องมีสถานะและผลลัพธ์ที่ตรวจสอบได้

## 11.3 Dependency Management

ตัวอย่าง:

หาก Step C ต้องใช้ Output จาก Step A และ B:

A + B → C

หาก A สำเร็จแต่ B ล้มเหลว Orchestrator ต้องประเมินว่า:

- C สามารถทำงานต่อได้หรือไม่
- ต้อง Retry B หรือไม่
- ต้องเปลี่ยน Workflow หรือไม่
- ต้องหยุดและแจ้งผู้ใช้หรือไม่

ห้ามส่ง Input ที่ไม่ครบให้ Step ถัดไปโดยไม่จัดการข้อจำกัดก่อน

## 11.4 Parallel Execution

ใช้ Parallel Execution เมื่อ:

- งานไม่มี Dependency ต่อกัน
- มี Input เพียงพอ
- การทำพร้อมกันไม่สร้าง Conflict
- ประโยชน์มากกว่าต้นทุน Coordination

ต้องมี Merge / Aggregation Step สำหรับรวมผลลัพธ์

ไม่ควรเปิด Parallel Tasks จำนวนมากเพียงเพื่อให้ดูเหมือนทำงานเร็วขึ้น

---

# 12. Workflow Examples

ตัวอย่างเหล่านี้แสดงให้เห็นว่า Orchestrator สามารถออกแบบ Workflow ตามเป้าหมายได้อย่างไร

## 12.1 Example A — Problem Solving

User Request:

"ช่วยวิเคราะห์ว่าทำไมกระบวนการทำงานนี้ถึงล่าช้า และเสนอแนวทางแก้ไข"

Workflow:

1. `figure-it-out` — วิเคราะห์ปัญหาและ Root Cause
2. `lets-find-out` — ตรวจสอบข้อมูลหรือกระบวนการเดิม หากจำเป็น
3. `make-a-plan` — จัดลำดับแนวทางแก้ไข
4. `get-it-done` — จัดทำข้อเสนอหรือแนวทางแก้ไข
5. `show-me-proof` — ตรวจสอบหลักฐานเมื่อมีการกำหนดให้ต้องยืนยันผล
6. `wrap-it-up` — สรุปและส่งมอบ

Workflow นี้อาจตัด `lets-find-out` ออกได้ หากมีข้อมูลเพียงพอแล้ว

## 12.2 Example B — Solution Design

User Request:

"ออกแบบ Solution สำหรับระบบใหม่"

Workflow:

1. `figure-it-out` — วิเคราะห์ความต้องการ
2. `make-a-plan` — วางแผนการออกแบบ
3. `get-it-done` — ออกแบบ Solution หลัก
4. Parallel เมื่อเหมาะสม:
   - `design-the-api`
   - `design-the-data`
   - `define-the-quality`
   - `secure-the-design`
5. `diagram-this` — สร้าง Diagram ที่จำเป็น
6. `diagram-what-if` — ตรวจ Diagram
7. `qa-what-if` — ท้าทาย Solution และ Specifications
8. แก้ไข Findings
9. `check-the-business` — ตรวจ Business Acceptance เมื่อจำเป็น
10. `show-me-proof` — ตรวจ Evidence
11. `wrap-it-up` — ส่งมอบ

Orchestrator ต้องเลือกเฉพาะ Specialist Skills ที่เกี่ยวข้องจริง ไม่จำเป็นต้องเรียกทุก Skill ในตัวอย่าง

## 12.3 Example C — Existing System Investigation

User Request:

"ช่วยสำรวจระบบเดิมและค้นหาว่ามี Business Logic อะไรซ่อนอยู่"

Workflow:

1. `lets-find-out` — สำรวจ Source Code, API, Database, Logs และ Workflow
2. `figure-it-out` — วิเคราะห์ Findings และ Business Requirements
3. `diagram-this` — สร้าง Diagram เพื่ออธิบายระบบ หากจำเป็น
4. `diagram-what-if` — ตรวจ Diagram
5. `wrap-it-up` — สรุป Findings, Evidence, Risks และ Unknowns

## 12.4 Example D — Change Request

User Request:

"มี Requirement ใหม่ ต้องการทราบว่ากระทบระบบเดิมอย่างไร"

Workflow:

1. `wait-what-changed` — เปรียบเทียบ Requirement เดิมและใหม่
2. `figure-it-out` — วิเคราะห์ผลกระทบ
3. Conditional Branch:
   - API Impact → `design-the-api`
   - Data Impact → `design-the-data`
   - Security Impact → `secure-the-design`
   - Quality Impact → `define-the-quality`
4. `get-it-done` — ปรับ Solution
5. `qa-what-if` — ทดสอบผลกระทบ
6. `show-me-proof` — ตรวจสอบ Evidence เมื่อจำเป็น
7. `wrap-it-up` — ส่งมอบ Change Documentation

## 12.5 Example E — Dynamic Workflow Without a Playbook

User Request:

"ช่วยวางแผนจัดงานสัมมนา ตั้งแต่เริ่มต้นจนจบ โดยดูแลทั้งกำหนดการ สถานที่ วิทยากร และการประชาสัมพันธ์"

หากไม่มี Playbook ที่ตรงกับงานนี้ `lazy-mode` ต้องออกแบบ Workflow ใหม่

ตัวอย่าง:

1. `figure-it-out` — ระบุเป้าหมาย ผู้เข้าร่วม งบประมาณ และข้อจำกัด
2. `make-a-plan` — สร้างแผนงานและ Milestones
3. Parallel Tasks:
   - สำรวจและเปรียบเทียบสถานที่
   - ค้นหาและประสานวิทยากร
   - ออกแบบกำหนดการ
   - วางแผนประชาสัมพันธ์
4. Conditional Approval:
   - ขออนุมัติงบประมาณ
   - ขออนุมัติสถานที่
   - ขออนุมัติรายชื่อวิทยากร
5. `get-it-done` — จัดทำเอกสารและสื่อที่จำเป็น
6. `check-the-business` — ตรวจสอบความพร้อมตามเป้าหมายงาน
7. `show-me-proof` — ตรวจสอบหลักฐานความพร้อม
8. `wrap-it-up` — จัดทำแผนดำเนินงานฉบับสุดท้าย

นี่เป็นตัวอย่างของการนำ Skills ที่มีอยู่มาประยุกต์ใช้กับงานที่ไม่มี Playbook สำเร็จรูป

หากมีงานที่ไม่เหมาะกับ Skills ที่มีอยู่ Orchestrator ต้องใช้ Tools หรือความสามารถที่เข้าถึงได้ หรือรายงานข้อจำกัดอย่างตรงไปตรงมา ห้ามฝืนเรียก Skill ที่ไม่เกี่ยวข้อง

---

# 13. Handoff Contract

ทุก Skill-to-Skill Handoff ต้องมี Context เพียงพอให้ผู้รับทำงานต่อได้ โดยไม่ต้องเริ่มวิเคราะห์ข้อมูลเดิมใหม่โดยไม่จำเป็น

ข้อมูลที่ควรส่งต่อ:

1. Objective
2. Context
3. Scope
4. Decisions
5. Requirements
6. Constraints
7. Assumptions
8. Dependencies
9. Deliverables
10. Open Issues
11. Evidence
12. Next Action

ส่งเฉพาะข้อมูลที่เกี่ยวข้อง ไม่สร้างเอกสารยาวโดยไม่จำเป็น

## 13.1 Context Preservation

Orchestrator ต้องรักษา:

- Previous Decisions
- Current Requirements
- Terminology
- Constraints
- Assumptions
- Open Issues
- Completed Deliverables
- Verification Results

ห้ามถามข้อมูลเดิมซ้ำหากมีอยู่แล้ว

## 13.2 Decision Tracking

เมื่อมีการเปลี่ยน Decision:

- บันทึก Decision เดิม
- บันทึก Decision ใหม่
- ระบุเหตุผลเมื่อทราบ
- ระบุ Skills และ Deliverables ที่ได้รับผลกระทบ
- ประเมิน Dependencies ใหม่
- ปรับ Workflow เมื่อจำเป็น

`wait-what-changed` สามารถใช้เมื่อจำเป็นต้องเปรียบเทียบการเปลี่ยนแปลงอย่างเป็นระบบ

## 13.3 Handoff Quality

Handoff ต้อง:

- อ่านเข้าใจได้โดยไม่ต้องย้อนอ่านบทสนทนาทั้งหมด
- มีโครงสร้างชัดเจน
- มีข้อมูลที่จำเป็นครบ
- เชื่อมโยง Decisions, Skills และ Workflow
- แยก Confirmed Facts ออกจาก Assumptions
- ระบุ Open Issues
- ระบุ Next Steps
- ไม่สร้างความขัดแย้งกับข้อมูลเดิม

---

# 14. Quality Governance and Verification

## 14.1 Risk-based Quality

ไม่ใช่ทุกงานต้องใช้ขั้นตอน QA ระดับเดียวกัน

Orchestrator ต้องประเมิน:

- Impact
- Complexity
- Failure Probability
- Reversibility
- Data Sensitivity
- Business Consequences
- User Expectations

งานง่ายใช้กระบวนการเรียบง่าย

งานที่มีผลกระทบสูงต้องมีการตรวจสอบที่เหมาะสม

## 14.2 Verification Gate

`show-me-proof` เป็น Formal Evidence Gate สำหรับ Workflow ที่กำหนดให้ต้องมี Verification

Rules:

- No Evidence = No Pass
- Failed Verification = Not Passed
- Findings ต้องถูกแก้ไขหรือรายงานอย่างชัดเจน
- Evidence ต้องสัมพันธ์กับ Deliverable
- Simulation ต้องแยกจาก Actual Execution

## 14.3 QA and Verification Are Different

`qa-what-if` และ `show-me-proof` มีหน้าที่ไม่เหมือนกัน

| Skill           | Purpose                             |
| --------------- | ----------------------------------- |
| `qa-what-if`    | ค้นหาปัญหาและจำลองสถานการณ์             |
| `show-me-proof` | ตรวจสอบว่าผลงานผ่านเกณฑ์ด้วยหลักฐานหรือไม่ |

การออกแบบที่ไม่มีปัญหาจากการจำลอง ไม่ได้แปลว่าผลงานผ่านการทดสอบจริง

## 14.4 Diagram QA Is Specialized

`diagram-what-if` เป็น QA เฉพาะ Diagram

ไม่ควรนำไปแทน `qa-what-if` สำหรับการตรวจสอบ Solution หรือ Work Product ประเภทอื่น

## 14.5 Business Acceptance

`check-the-business` ตรวจสอบว่า Deliverable ตอบโจทย์ทางธุรกิจหรือผู้ใช้งานหรือไม่

ไม่ใช่สิ่งเดียวกับ Technical QA

การจำลอง UAT ไม่ใช่หลักฐานว่า Stakeholder จริงอนุมัติแล้ว

---

# 15. Failure Handling and Workflow Adaptation

## 15.1 Failure Types

Workflow ต้องรองรับ Failure หลายประเภท:

- Missing Input
- Invalid Input
- Skill Failure
- Tool Failure
- Dependency Failure
- Timeout
- Quality Failure
- Verification Failure
- Approval Rejection
- External Resource Unavailable
- Scope Change

## 15.2 Failure Response

เมื่อเกิด Failure ให้ Orchestrator:

1. ระบุ Step ที่ล้มเหลว
2. ตรวจสอบสาเหตุ
3. ประเมินผลกระทบ
4. ตรวจสอบว่าสามารถ Retry ได้หรือไม่
5. พิจารณา Alternative Path
6. ปรับ Workflow หากจำเป็น
7. แจ้งผู้ใช้เมื่อมี Blocker สำคัญ

## 15.3 Retry Policy

Retry ต้องมีเหตุผล

ตัวอย่าง:

- Temporary Tool Failure → Retry
- Invalid Requirements → กลับไปแก้ Input
- QA Failure → ส่ง Findings กลับไปแก้ไข
- Missing Approval → หยุดรอ
- Unrecoverable Failure → Stop และรายงาน

ห้าม Retry วนไปเรื่อย ๆ โดยไม่มีเงื่อนไขหยุด

## 15.4 Workflow Replanning

เมื่อ Requirement เปลี่ยนระหว่างทำงาน:

- ประเมิน Impact
- ตรวจสอบ Steps ที่เสร็จแล้ว
- ตรวจสอบ Steps ที่ยังไม่เริ่ม
- ตรวจสอบ Outputs ที่ยังใช้ได้
- ระบุ Steps ที่ต้องทำใหม่
- ปรับ Dependencies
- Revalidate Workflow

อย่าทำงานทั้งหมดใหม่หากมีเพียงบางส่วนที่ได้รับผลกระทบ

---

# 16. Playbook Lifecycle and Learning

## 16.1 Playbook Lifecycle

เสนอ Lifecycle ดังนี้:

Draft → Reviewed → Approved → Active → Improved → Retired

ความหมาย:

- Draft: สร้างขึ้นใหม่
- Reviewed: ผ่านการตรวจสอบโครงสร้าง
- Approved: ได้รับอนุมัติให้นำไปใช้เป็นมาตรฐาน
- Active: พร้อมใช้งาน
- Improved: ปรับปรุงจากการใช้งาน
- Retired: เลิกใช้งาน

Playbook ที่ยังไม่ Approved ต้องไม่ถูกแสดงเป็นมาตรฐานที่รับรองแล้ว

## 16.2 When to Create a New Playbook

ไม่ควรสร้าง Playbook ใหม่จากทุก Workflow

ควรพิจารณาเมื่อ:

- งานมีรูปแบบที่นำกลับมาใช้ซ้ำได้
- Workflow มีขั้นตอนที่ชัดเจน
- มีประโยชน์ในการลดต้นทุนครั้งถัดไป
- มีความแตกต่างจาก Playbook เดิมอย่างมีนัยสำคัญ
- มีผลลัพธ์หรือประสบการณ์เพียงพอที่จะนำมาปรับปรุง

## 16.3 Playbook Improvement

Orchestrator สามารถประเมิน:

- Steps ที่ไม่จำเป็น
- Steps ที่มักล้มเหลว
- Dependencies ที่มีปัญหา
- จุดที่ใช้เวลามาก
- จุดที่มี Rework
- QA Findings ที่เกิดซ้ำ
- Deliverables ที่ควรปรับปรุง

นำข้อมูลเหล่านี้มาเสนอการปรับปรุง Playbook

## 16.4 Learning Boundaries

การเรียนรู้จาก Workflow ไม่ได้หมายความว่า Orchestrator สามารถแก้ไข Playbook มาตรฐานได้เองโดยไม่มีการควบคุม

ต้องแยก:

- Execution-specific Changes
- Proposed Playbook Improvements
- Approved Playbook Updates

การอนุมัติการบันทึกหรือแก้ไข Playbook ต้องเป็นไปตามนโยบายที่กำหนด

**Open Decision:** ยังไม่ได้สรุปว่า Playbook ใหม่ที่มีประโยชน์ควรถูกบันทึกเป็น Draft โดยอัตโนมัติ หรือให้เสนอผู้ใช้อนุมัติก่อนสร้างรายการใน Library

ระหว่างที่ยังไม่ตัดสินใจ ให้ถือว่า Orchestrator สามารถเสนอและเตรียม Playbook ได้ แต่ไม่ควรอ้างว่าได้รับอนุมัติหรือบันทึกเป็น Active Playbook แล้ว

---

# 17. Token Efficiency and Execution Strategy

## 17.1 Minimum Total Cost

ลดต้นทุนรวม ไม่ใช่เพียงลด Token

ต้องพิจารณา:

- Token Usage
- Execution Time
- Coordination Cost
- Context Switching
- Rework
- Tool Calls
- Agent / Session Cost
- Risk of Failure

## 17.2 Avoid Unnecessary Work

- ไม่เรียกทุก Skill
- ไม่สร้าง Playbook ทุกครั้ง
- ไม่ทำ Analysis ซ้ำ
- ไม่ส่ง Context ซ้ำโดยไม่จำเป็น
- ไม่ทำ Parallel Work ที่ไม่มีประโยชน์
- ไม่สร้างเอกสารซ้ำซ้อน
- ไม่ทำ Verification ซ้ำโดยไม่มีเหตุผล

## 17.3 Agent and Session Policy

ไม่สร้าง Agent หรือ Session เพิ่มโดยอัตโนมัติ

พิจารณาเมื่อ:

- งานสามารถแยกความรับผิดชอบได้
- การทำ Parallel มีประโยชน์จริง
- คุณภาพที่เพิ่มขึ้นคุ้มกับต้นทุน
- มีวิธีส่ง Context ที่เชื่อถือได้

หากต้องใช้ Session ใหม่แต่ไม่สามารถเปิดให้เองได้ ให้ `lazy-mode` เตรียม Prompt Handoff เพื่อให้ผู้ใช้เปิด Session แยก

Orchestrator ยังคงเป็นจุดประสานงานหลัก

---

# 18. Security and Permission Boundaries

Autonomy ไม่ได้หมายถึงสิทธิ์ในการทำทุกอย่าง

Orchestrator และ Skills ต้องเคารพ:

- User Authorization
- Tool Permissions
- External System Permissions
- Data Access Rules
- Privacy Requirements
- Irreversible Action Constraints

ตัวอย่าง Actions ที่ต้องระวัง:

- Commit
- Push
- Merge
- Delete
- Publish
- Send
- Purchase
- Change Permissions
- Modify External Resources

ห้ามทำ Action ที่ไม่ได้รับอนุญาต แม้ Workflow จะกำหนดขั้นตอนนั้นไว้ก็ตาม

Playbook เป็นเพียงแนวทางการทำงาน ไม่สามารถเพิ่มสิทธิ์เหนือกว่าผู้ใช้หรือ Tools ได้

---

# 19. Development Standards

## 19.1 Skill Specification

ทุก Skill ควรมี:

1. Name
2. Invocation
3. Purpose
4. Responsibilities
5. Inputs
6. Outputs
7. Execution Rules
8. Boundaries
9. Dependencies
10. Failure Handling
11. Verification Requirements
12. Standalone Behavior
13. Orchestration Behavior

## 19.2 Standalone Compatibility

ทุก Skill ต้องทำงานได้โดยไม่สมมติว่ามี `lazy-mode` เตรียม Context ให้แล้ว

## 19.3 Orchestration Compatibility

ทุก Skill ต้องสามารถ:

- รับ Context จาก Workflow
- รับ Inputs ตาม Contract
- ทำงานตาม Scope
- ส่ง Outputs กลับ
- รายงานสถานะ
- ระบุ Failure
- ระบุ Dependencies
- แยก Facts และ Assumptions

## 19.4 Playbook Specification

ทุก Playbook ต้องมี:

- Purpose
- Trigger Conditions
- Inputs
- Workflow Steps
- Dependencies
- Conditions
- Expected Outputs
- Quality Gates
- Failure Handling
- Completion Criteria
- Reusability Parameters
- Version and Status

## 19.5 Workflow Specification

ทุก Workflow ต้องสามารถอธิบายและตรวจสอบได้:

- Objective
- Scope
- Steps
- Skills and Tools
- Dependencies
- Conditions
- Parallel Execution
- Iterations
- Approval Gates
- Verification
- Deliverables
- Completion Criteria

## 19.6 Adaptive Complexity

ใช้กระบวนการที่เล็กที่สุดเท่าที่จะทำให้งานสำเร็จได้อย่างน่าเชื่อถือ

เพิ่มความเข้มงวดตาม Risk, Complexity, Uncertainty และ Impact

---

# 20. Current Decisions and Open Questions

## 20.1 Confirmed Decisions

### Framework

- LaziqueStack เป็น General-purpose AI Skill Framework
- Tagline: Less effort. More clever.
- Core Philosophy: Professional Laziness
- Framework ต้องไม่ผูกกับอาชีพหรือ Domain ใดเป็นพิเศษ
- ใช้ Dual Entry Point
- ทุก Skill เรียกใช้งานโดยตรงได้
- `lazy-mode` เป็น Central Orchestrator สำหรับ Full Workflow
- Standalone Skill ห้ามเรียก Skills อื่นเองโดยอัตโนมัติ

### Skills

- มีทั้งหมด 20 Skills
- Meta 2
- Core 16
- Optional 2
- ชื่อ Skills ตามรายการใน Section 9
- Specialist Skills ต้องรักษาขอบเขตความรับผิดชอบของตนเอง

### Workflow and Playbook

- ต้องมี Playbook System
- Playbook เป็น Reusable Workflow Blueprint ไม่ใช่ Skill
- `lazy-mode` ต้องออกแบบ Workflow ใหม่ได้เอง
- ไม่จำเป็นต้องมี Playbook ก่อนจึงจะทำงานได้
- Workflow ต้องรองรับ Sequential, Parallel, Conditional, Iterative และ Human Approval
- `lazy-mode` เป็นผู้ควบคุมการประสานงาน
- Workflow Engine เป็นกลไกจัดการการดำเนิน Workflow
- Skill Registry เป็นทะเบียนความสามารถของ Skills
- Playbook Library เป็นแหล่งเก็บ Workflow ที่นำกลับมาใช้ซ้ำ

### Quality

- `show-me-proof` เป็น Evidence-based Quality Gate
- No Evidence, No Pass.
- No Pass, No Delivery.
- Verification ต้องเหมาะกับประเภทของงาน
- Simulation ต้องแยกจาก Actual Execution

## 20.2 Open Decisions

รายการต่อไปนี้ยังต้องพิจารณา:

1. Playbook Auto-save Policy — บันทึกเป็น Draft อัตโนมัติ หรือเสนอผู้ใช้ก่อน
2. Playbook Approval — ใครเป็นผู้อนุมัติ Playbook ให้เป็น Active
3. Playbook Versioning — วิธีจัดการเวอร์ชันและการย้อนกลับ
4. Workflow Persistence — จะเก็บ Workflow State อย่างไร
5. Workflow Visualization — รูปแบบการแสดง Workflow ให้ผู้ใช้
6. Skill Registry Implementation — รูปแบบการจัดเก็บ Registry
7. Workflow Engine Implementation — จะใช้กลไกหรือเทคโนโลยีใด
8. Diagram Expansion — จะอนุมัติ Diagram Types เพิ่มเติมอีก 9 ประเภทหรือไม่
9. Token Analytics — วิธีวัดและแสดง Token Usage / Cost

อย่าเขียน Open Decisions ให้กลายเป็น Confirmed Decisions จนกว่าจะได้รับการตัดสินใจ

---

# 21. Recommended Development Roadmap

## Phase 1 — Foundation

เป้าหมาย: วางรากฐาน Framework

- กำหนด Skill Specification Template
- กำหนด Playbook Specification Template
- กำหนด Workflow Definition
- กำหนด Handoff Contract
- กำหนด Skill Registry Structure
- กำหนด Invocation Rules

## Phase 2 — Orchestration Core

เป้าหมาย: ทำให้ `lazy-mode` สามารถออกแบบและควบคุม Workflow ได้

- Intent Understanding
- Capability Discovery
- Playbook Discovery
- Workflow Design
- Workflow Validation
- Skill Selection
- Dependency Management
- Execution Control
- Workflow Adaptation

## Phase 3 — Playbook System

เป้าหมาย: ทำให้ Workflow นำกลับมาใช้ซ้ำได้

- Playbook Library
- Playbook Templates
- Playbook Selection
- Playbook Customization
- Playbook Lifecycle
- Versioning
- Reusability Evaluation

## Phase 4 — Skill Development

เป้าหมาย: พัฒนา Skills ให้ทำงานได้ทั้ง Standalone และ Orchestrated

- Meta Skills
- Core Skills
- Optional Skills
- Skill Registry Integration
- Input / Output Contracts

พัฒนาโดยพิจารณา Dependencies และความสำคัญ ไม่จำเป็นต้องทำตามลำดับหมายเลขอย่างเคร่งครัด

## Phase 5 — Workflow Execution

เป้าหมาย: ทำให้ Workflow สามารถดำเนินงานจริงได้

- Sequential Execution
- Parallel Execution
- Conditional Routing
- Iteration
- Approval Handling
- Failure Recovery
- State Tracking

## Phase 6 — Quality and Delivery

เป้าหมาย: สร้างความน่าเชื่อถือของผลลัพธ์

- QA Integration
- Evidence Collection
- Verification Gate
- Business Acceptance
- Final Handoff
- Git / PR Workflow

## Phase 7 — Optimization and Learning

เป้าหมาย: ลดต้นทุนและเพิ่ม Reusability

- Token Analytics
- Workflow Analytics
- Playbook Improvement
- Skill Performance Evaluation
- Failure Pattern Analysis
- Execution Optimization

---

# 22. Acceptance Criteria for LaziqueStack

Framework จะถือว่ามีรากฐานพร้อมใช้งานเมื่อผ่านเงื่อนไขต่อไปนี้

## A. Direct Invocation

- ผู้ใช้เรียก Skill ใดก็ได้โดยตรง
- Skill ทำงานเฉพาะ Scope ของตัวเอง
- Skill ไม่เรียก Skill อื่นเองโดยอัตโนมัติ
- Skill ตรวจ Context ก่อนถาม
- Skill รายงานผลและข้อจำกัดได้

## B. Orchestrator

- `lazy-mode` เข้าใจเป้าหมายของผู้ใช้
- ค้นหา Skills จาก Registry ได้
- ค้นหา Playbook ที่เกี่ยวข้องได้
- สร้าง Workflow ใหม่ได้แม้ไม่มี Playbook
- กำหนด Dependencies ได้
- เลือก Sequential / Parallel / Conditional / Iterative ได้
- จัดการ Approval ได้
- ติดตาม Execution ได้
- ปรับ Workflow เมื่อเกิดปัญหาได้
- ตรวจสอบ Completion Criteria ได้

## C. Playbook System

- จัดเก็บ Workflow Blueprint ได้
- ค้นหา Playbook ตามเป้าหมายได้
- ปรับ Playbook ให้เข้ากับ Context ได้
- แยก Draft, Approved และ Active ได้
- ไม่ถือว่า Workflow ทุกอันต้องกลายเป็น Playbook
- สามารถเสนอ Playbook ใหม่จาก Workflow ที่มีคุณค่าในการนำกลับมาใช้ซ้ำได้

## D. Workflow Execution

- ส่ง Input และ Output ระหว่าง Steps ได้
- จัดการ Dependencies ได้
- รวม Parallel Results ได้
- จัดการ Conditional Branches ได้
- จัดการ Iteration และ Exit Conditions ได้
- จัดการ Failure และ Retry ได้
- หยุดรอ Approval ได้

## E. Quality and Delivery

- แยก QA จาก Verification
- ตรวจ Evidence ได้
- ไม่อ้างผลลัพธ์ที่ยังไม่ได้ตรวจสอบ
- จัดการ Failed Verification ได้
- ส่งมอบ Handoff ที่มี Context ครบถ้วนได้

## F. Efficiency

- ไม่เรียกทุก Skill โดยไม่จำเป็น
- ไม่สร้าง Workflow ซับซ้อนเกินงาน
- ไม่ทำงานซ้ำโดยไม่จำเป็น
- นำ Outputs กลับมาใช้ซ้ำได้
- ลด Token และ Coordination Cost
- รักษาคุณภาพและความน่าเชื่อถือ

---

# 23. Final Framework Definition

LaziqueStack is a general-purpose AI Skill Framework that combines specialized Skills, reusable Playbooks, and intelligent Workflow Orchestration.

Users can invoke any Skill independently for focused work or use `lazy-mode` for complete workflows.

The Orchestrator does more than select Skills. It understands the desired outcome, discovers available capabilities, selects or creates Playbooks, designs new Workflows, coordinates execution, adapts to changing conditions, verifies results, and manages delivery.

Playbooks provide reusable workflows, while Dynamic Workflow Design ensures that LaziqueStack can handle tasks that have never been defined before.

Skills provide capabilities. Playbooks provide reusable processes. The Workflow Engine manages execution. The Orchestrator brings everything together.

**Less effort. More clever.**

**Use any Skill independently. Use the Orchestrator when you need the whole Stack.**
---
tags: [skill-creator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

we need to rename User.name to fullName and add a required phone number to users. prod has around 2M users. schema is in prisma/

Input files: prisma/schema.prisma, prisma/migrations/

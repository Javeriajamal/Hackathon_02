# Tasks: List Tasks

**Input**: Design documents from `/specs/002_list_tasks.md`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Task Breakdown

### Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan
- [ ] T002 Initialize Python 3.13 project with necessary dependencies
- [ ] T003 [P] Configure linting and formatting tools

---

### Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [ ] T004 Create in-memory task collection framework
- [ ] T005 [P] Implement unique identifier generation mechanism
- [ ] T006 [P] Setup basic CLI framework structure
- [ ] T007 Create base Task model with validation framework
- [ ] T008 Configure error handling and logging infrastructure
- [ ] T009 Setup environment configuration management

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

### Phase 3: User Story 1 - View All Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to view all tasks they have added during their session so that they can see what they need to do and track their progress.

**Independent Test**: Can be fully tested by adding a few tasks and then using the list command to verify all tasks are displayed with their correct details.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T010 [P] [US1] Contract test for list tasks endpoint in tests/contract/test_list_tasks.py
- [ ] T011 [P] [US1] Integration test for list tasks user journey in tests/integration/test_list_tasks.py

### Implementation for User Story 1

- [ ] T012 [P] [US1] Update Task model to support listing in src/models/task.py (depends on T007)
- [ ] T013 [P] [US1] Create TaskService method for retrieving all tasks in src/services/task_service.py (depends on T004, T012)
- [ ] T014 [US1] Implement get_all_tasks method in src/services/task_service.py (depends on T013)
- [ ] T015 [US1] Implement consistent ordering of tasks in src/services/task_service.py (depends on T014)
- [ ] T016 [US1] Add handling for empty task collection in src/services/task_service.py (depends on T014)
- [ ] T017 [US1] Add CLI command for listing tasks in src/cli/cli_interface.py (depends on T013)
- [ ] T018 [US1] Implement basic task display format in src/cli/cli_interface.py (depends on T017)

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

### Phase 4: User Story 2 - View Task Status (Priority: P2)

**Goal**: Enable users to see the completion status of each task so that they can track which tasks they have completed and which are still pending.

**Independent Test**: Can be tested by adding tasks, marking some as complete (if functionality exists), and verifying the status is correctly shown when listing tasks.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T019 [P] [US2] Contract test for task status display in tests/contract/test_task_status.py
- [ ] T020 [P] [US2] Integration test for task status functionality in tests/integration/test_task_status.py

### Implementation for User Story 2

- [ ] T021 [P] [US2] Update Task model to ensure status field is properly accessible in src/models/task.py (depends on T012)
- [ ] T022 [US2] Update TaskService to include status in task listings in src/services/task_service.py (depends on T021)
- [ ] T023 [US2] Update CLI display to show completion status in src/cli/cli_interface.py (depends on T022)
- [ ] T024 [US2] Integrate with User Story 1 components (if needed)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

### Phase 5: User Story 3 - View Task Details (Priority: P3)

**Goal**: Enable users to see all the details of their tasks when they list them so that they can understand what each task involves without needing to look elsewhere.

**Independent Test**: Can be tested by adding tasks with titles and descriptions and verifying all details are displayed properly in the list.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T025 [P] [US3] Contract test for detailed task display in tests/contract/test_task_details.py
- [ ] T026 [P] [US3] Integration test for detailed task listing in tests/integration/test_task_details.py

### Implementation for User Story 3

- [ ] T027 [P] [US3] Update Task model to ensure all details are accessible for display in src/models/task.py (depends on T021)
- [ ] T028 [US3] Update TaskService to format task details for display in src/services/task_service.py (depends on T027)
- [ ] T029 [US3] Update CLI to display comprehensive task details in src/cli/cli_interface.py (depends on T028)
- [ ] T030 [US3] Implement readable display format with proper formatting in src/cli/cli_interface.py (depends on T029)
- [ ] T031 [US3] Handle tasks with no descriptions gracefully in src/cli/cli_interface.py (depends on T030)

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

### Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] TXXX [P] Documentation updates in docs/
- [ ] TXXX Code cleanup and refactoring
- [ ] TXXX Performance optimization across all stories
- [ ] TXXX [P] Additional unit tests (if requested) in tests/unit/
- [ ] TXXX Security hardening
- [ ] TXXX Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for list tasks endpoint in tests/contract/test_list_tasks.py"
Task: "Integration test for list tasks user journey in tests/integration/test_list_tasks.py"

# Launch all models for User Story 1 together:
Task: "Update Task model to support listing in src/models/task.py"
Task: "Create TaskService method for retrieving all tasks in src/services/task_service.py"
```

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

## Preconditions

- Python 3.13 environment is set up
- Project structure has been initialized
- Basic CLI framework is in place
- In-memory storage mechanism is available
- Task model with basic validation is implemented
- Tasks can be added to the system (Add Task feature implemented)

## Postconditions

- Users can view all tasks via the CLI list command
- Tasks are displayed with unique identifiers, titles, descriptions, and completion status
- Empty task list is handled with appropriate messaging
- Tasks are displayed in consistent order
- Task details are presented in a clear, readable format
- All user stories are independently testable and functional
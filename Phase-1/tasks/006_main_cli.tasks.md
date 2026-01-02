# Tasks: Main CLI Menu

**Input**: Design documents from `/specs/006_main_cli.md`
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

### Phase 3: User Story 1 - Interactive Menu Navigation (Priority: P1) 🎯 MVP

**Goal**: Enable users to navigate the interactive menu system so that they can easily perform all Todo operations without remembering command syntax.

**Independent Test**: Can be fully tested by launching the application and navigating through all menu options to verify each function works correctly.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T010 [P] [US1] Contract test for main menu interface in tests/contract/test_main_menu.py
- [ ] T011 [P] [US1] Integration test for menu navigation user journey in tests/integration/test_menu_navigation.py

### Implementation for User Story 1

- [ ] T012 [P] [US1] Update main.py to implement interactive menu loop in src/main.py (depends on T006)
- [ ] T013 [US1] Implement menu display function in src/main.py (depends on T012)
- [ ] T014 [US1] Create menu options display (1-7) in src/main.py (depends on T013)
- [ ] T015 [US1] Implement user input collection for menu selection in src/main.py (depends on T014)
- [ ] T016 [US1] Add input validation for menu selections (1-7) in src/main.py (depends on T015)
- [ ] T017 [US1] Implement navigation flow between menu and operations in src/main.py (depends on T016)
- [ ] T018 [US1] Add error handling for invalid menu selections in src/main.py (depends on T017)

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

### Phase 4: User Story 2 - Persistent Task Management (Priority: P1)

**Goal**: Enable tasks to persist in memory throughout the entire session so that users can perform multiple operations on their tasks during a single runtime.

**Independent Test**: Can be tested by adding tasks, performing other operations, then verifying the tasks still exist.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T019 [P] [US2] Contract test for task persistence in tests/contract/test_task_persistence.py
- [ ] T020 [P] [US2] Integration test for persistent task management in tests/integration/test_task_persistence.py

### Implementation for User Story 2

- [ ] T021 [P] [US2] Ensure TaskService maintains in-memory persistence in src/services/task_service.py (depends on T004)
- [ ] T022 [US2] Update main.py to maintain TaskService instance throughout session in src/main.py (depends on T021)
- [ ] T023 [US2] Verify tasks persist across menu operations in src/main.py (depends on T022)
- [ ] T024 [US2] Test task persistence with multiple operations in src/main.py (depends on T023)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

### Phase 5: User Story 3 - Task Operations Through Menu (Priority: P1)

**Goal**: Enable users to perform all task operations (add, view, update, delete, mark complete/incomplete) through the interactive menu so that they can manage their tasks efficiently.

**Independent Test**: Can be tested by navigating to each menu option and verifying the corresponding operation works as expected.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T025 [P] [US3] Contract test for menu option 1 (Add Task) in tests/contract/test_menu_add_task.py
- [ ] T026 [P] [US3] Contract test for menu option 2 (View All Tasks) in tests/contract/test_menu_view_tasks.py
- [ ] T027 [P] [US3] Contract test for menu option 3 (Update Task) in tests/contract/test_menu_update_task.py
- [ ] T028 [P] [US3] Contract test for menu option 4 (Delete Task) in tests/contract/test_menu_delete_task.py
- [ ] T029 [P] [US3] Contract test for menu option 5 (Mark Complete) in tests/contract/test_menu_complete_task.py
- [ ] T030 [P] [US3] Contract test for menu option 6 (Mark Incomplete) in tests/contract/test_menu_incomplete_task.py
- [ ] T031 [P] [US3] Contract test for menu option 7 (Exit) in tests/contract/test_menu_exit.py

### Implementation for User Story 3

- [ ] T032 [P] [US3] Implement option 1: Add Task functionality in src/main.py (depends on T012)
- [ ] T033 [US3] Implement option 2: View All Tasks functionality in src/main.py (depends on T032)
- [ ] T034 [US3] Implement option 3: Update Task functionality in src/main.py (depends on T033)
- [ ] T035 [US3] Implement option 4: Delete Task functionality in src/main.py (depends on T034)
- [ ] T036 [US3] Implement option 5: Mark Task Complete functionality in src/main.py (depends on T035)
- [ ] T037 [US3] Implement option 6: Mark Task Incomplete functionality in src/main.py (depends on T036)
- [ ] T038 [US3] Implement option 7: Exit functionality in src/main.py (depends on T037)
- [ ] T039 [US3] Add success message handling for all operations in src/main.py (depends on T038)
- [ ] T040 [US3] Add error message handling for all operations in src/main.py (depends on T039)
- [ ] T041 [US3] Implement return to menu after each operation in src/main.py (depends on T040)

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
Task: "Contract test for main menu interface in tests/contract/test_main_menu.py"
Task: "Integration test for menu navigation user journey in tests/integration/test_menu_navigation.py"

# Launch all models for User Story 1 together:
Task: "Update main.py to implement interactive menu loop in src/main.py"
Task: "Implement menu display function in src/main.py"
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
- All Phase-1 task operations (Add, List, Update, Delete, Complete, Incomplete) are implemented
- In-memory storage mechanism is available and functional
- Task model with basic validation is implemented
- All existing CLI commands work as expected

## Postconditions

- Users can interact with the Todo application through an interactive menu system
- Tasks persist in memory throughout the session
- All core functionality (add, list, update, delete, mark complete/incomplete) is accessible through the menu
- Application terminates cleanly when requested
- User receives clear feedback for all operations
- Invalid inputs are handled gracefully with appropriate error messages
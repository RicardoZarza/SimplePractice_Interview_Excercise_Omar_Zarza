# QA Checklist – Tasks Module (Happy Path)

## 1. Preconditions
- User is logged in successfully.
- User has access to the Tasks module.
- Tasks page loads without visual or console errors.

# 2. Navigation
- [ ] User can open the Tasks page from the left navigation menu.
- [ ] Existing tasks are displayed in a list.
- [ ] The following elements are visible:
  - Search box
  - Sorting dropdown
  - Assigned to filter
  - Add quick task link
  - Create task button

# 3. Sorting

## 3.1 Assigned To sorting
- [ ] User can sort tasks by "Assigned to".
- [ ] Sorting reorders the list correctly.

## 3.2 Custom sorting
Verify the Custom sort menu includes:
- [ ] Custom
- [ ] Due date
- [ ] Date created
- [ ] Priority

For each option:
- [ ] Selecting the sort option rearranges tasks correctly according to the chosen criteria.

# 4. Search Box
- [ ] User can enter text into the search box.
- [ ] Tasks are filtered dynamically based on task name.
- [ ] Clearing the search box restores the full list.

# 5. Create a Task (Full Modal)

## 5.1 Opening modal
- [ ] Clicking "Create task" opens the creation panel/modal.
- [ ] All fields are present:
  - Task name (required)
  - Description (optional)
  - Due date and time (optional)
  - Priority (optional)
  - Client (optional)
  - Assigned to (optional)
  - Attachments (optional)
- [ ] Buttons "Save" and "Cancel" are visible.

## 5.2 Required fields
- [ ] Only Task name is required.
- [ ] Attempting to save with an empty name triggers a validation error.

## 5.3 Field limits
- [ ] Task name allows up to 500 characters.
- [ ] Description allows up to 5000 characters.

## 5.4 Optional field behavior
- [ ] User can select a due date from the date picker.
- [ ] User can select a time.
- [ ] User can choose a priority: None, Critical, High, Medium, Low.
- [ ] User can select a client from the dropdown list.
- [ ] User can select team members under "Assigned to".
- [ ] User can add attachments if desired.

## 5.5 Saving
- [ ] Clicking "Save" closes the modal.
- [ ] New task appears in the task list.
- [ ] Task fields display correctly (name, client, priority, assigned to, etc.).

# 6. Add Quick Task
- [ ] Clicking "Add quick task" inserts an inline editable row instead of opening the modal.
- [ ] Only Task name is required.
- [ ] Saving the quick task adds it to the list immediately.

# 7. Editing a Task
- [ ] Clicking the arrow on the right of any task opens the Edit Task panel (for incomplete tasks).
- [ ] User can edit task name, description, priority, due date and time, client, assigned to, and attachments.
- [ ] User can remove optional fields.
- [ ] Saving updates the task successfully.
- [ ] If the user clicks Cancel while having unsaved changes, a discard confirmation modal appears.

# 8. Marking a Task Complete
- [ ] Clicking the checkbox marks the task as completed.
- [ ] Completed task displays a completion date.

# 9. Viewing a Completed Task
- [ ] Clicking the arrow on a completed task opens the View Task modal.
- [ ] Modal is read-only except for the Delete option.
- [ ] User can close the modal with "OK".
- [ ] Delete button is visible.

# 10. Delete a Task
- [ ] Delete option appears on all tasks (completed or not).
- [ ] Clicking delete opens a confirmation modal.
- [ ] Confirming deletes the task from the list.
- [ ] Canceling keeps the task.

# 11. Cancel and Discard Confirmation
Applies to creating and editing tasks:
- [ ] Clicking Cancel shows a discard confirmation modal.
- [ ] Choosing to discard closes the modal and returns to the task list.
- [ ] Choosing to stay keeps the modal open.

# 12. UI and UX Validation
- [ ] Dropdowns render properly without misalignment.
- [ ] No truncated text, overflow, or layout breakage.
- [ ] Task list updates smoothly after actions.
- [ ] Icons, spacing, and layout follow the platform design system.

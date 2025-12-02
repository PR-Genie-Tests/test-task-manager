import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import TaskForm from '../../frontend/components/TaskForm';

test('renders TaskForm input fields', () => {
  render(<TaskForm onSubmit={() => {}} />);
  expect(screen.getByLabelText(/task name/i)).toBeInTheDocument();
  expect(screen.getByLabelText(/priority/i)).toBeInTheDocument();
  expect(screen.getByLabelText(/due date/i)).toBeInTheDocument();
  expect(screen.getByLabelText(/description/i)).toBeInTheDocument();
  expect(screen.getByLabelText(/assignee/i)).toBeInTheDocument();
});

test('calls onSubmit with form data', () => {
  const mockSubmit = jest.fn();
  render(<TaskForm onSubmit={mockSubmit} />);
  fireEvent.change(screen.getByLabelText(/task name/i), { target: { value: 'Task X' } });
  fireEvent.click(screen.getByRole('button', { name: /create task/i }));
  expect(mockSubmit).toHaveBeenCalledWith(expect.objectContaining({ name: 'Task X' }));
});

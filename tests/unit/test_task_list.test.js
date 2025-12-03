import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import TaskList from '../../frontend/components/TaskList';

const tasksMock = [
  { id: 1, name: 'Task A', status: 'pending', priority: 3, due_date: '2025-12-01' },
  { id: 2, name: 'Task B', status: 'completed', priority: 5, due_date: '2025-11-15' }
];

test('renders task names', () => {
  render(<TaskList tasks={tasksMock} />);
  expect(screen.getByText('Task A')).toBeInTheDocument();
  expect(screen.getByText('Task B')).toBeInTheDocument();
});

test('filters pending tasks', () => {
  render(<TaskList tasks={tasksMock} />);
  fireEvent.change(screen.getByRole('combobox', { name: /filter/i }), { target: { value: 'pending' } });
  expect(screen.getByText('Task A')).toBeInTheDocument();
  expect(screen.queryByText('Task B')).toBeNull();
});

test('calls onTaskClick when task clicked', () => {
  const handleClick = jest.fn();
  render(<TaskList tasks={tasksMock} onTaskClick={handleClick} />);
  fireEvent.click(screen.getByText('Task A'));
  expect(handleClick).toHaveBeenCalledTimes(1);
});

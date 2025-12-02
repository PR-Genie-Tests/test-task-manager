import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import UserProfile from '../../frontend/components/UserProfile';

const dummyUser = {
  username: 'john',
  email: 'john@example.com',
  avatar: '',
  created_at: '2023-01-01',
  stats: { completed: 5 }
};

test('displays user information', () => {
  render(<UserProfile user={dummyUser} onUpdateProfile={() => {}} />);
  expect(screen.getByText('john')).toBeInTheDocument();
  expect(screen.getByText('john@example.com')).toBeInTheDocument();
  expect(screen.getByText(/tasks completed/i)).toHaveTextContent('5');
});

test('allows edit and save profile', () => {
  const onUpdate = jest.fn();
  render(<UserProfile user={dummyUser} onUpdateProfile={onUpdate} />);
  fireEvent.click(screen.getByText(/edit profile/i));
  fireEvent.change(screen.getByLabelText(/first name/i), { target: { value: 'John' } });
  fireEvent.click(screen.getByText(/save/i));
  expect(onUpdate).toHaveBeenCalledWith(expect.objectContaining({ firstName: 'John' }));
});

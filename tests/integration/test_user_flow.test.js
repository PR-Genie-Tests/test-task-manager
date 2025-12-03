import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import App from '../../frontend/App';

test('User can update profile information', () => {
    render(<App />);
    fireEvent.click(screen.getByText(/profile/i));
    fireEvent.click(screen.getByText(/edit profile/i));

    fireEvent.change(screen.getByLabelText(/first name/i), { target: { value: 'Test' } });
    fireEvent.click(screen.getByText(/save/i));

    expect(screen.getByText(/test/i)).toBeInTheDocument();
});

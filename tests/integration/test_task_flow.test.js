import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import App from '../../frontend/App';

test('User can create a new task and see it in the list', async () => {
    render(<App />);
    
    fireEvent.click(screen.getByText(/new task/i));

    fireEvent.change(screen.getByLabelText(/task name/i), { target: { value: 'Integration Test Task' } });
    fireEvent.change(screen.getByLabelText(/due date/i), { target: { value: '2025-12-31' } });
    fireEvent.click(screen.getByText(/create task/i));

    await waitFor(() => {
        expect(screen.getByText('Integration Test Task')).toBeInTheDocument();
    });
});

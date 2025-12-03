import { render, screen, fireEvent } from '@testing-library/react';
import Notifications from '../../frontend/components/notifications';

test('User can see a notification and mark as read', () => {
    const sampleNotifications = [
        { id: 1, message: 'New Task Assigned', read: false },
        { id: 2, message: 'Task Overdue', read: false }
    ];

    render(<Notifications notifications={sampleNotifications} />);
    expect(screen.getByText(/new task assigned/i)).toBeInTheDocument();

    fireEvent.click(screen.getByTestId('mark-read-1'));
    expect(screen.queryByText(/new task assigned/i)).not.toBeInTheDocument();
});

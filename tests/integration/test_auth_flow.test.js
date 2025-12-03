import { render, screen, fireEvent } from '@testing-library/react';
import App from '../../frontend/App';

test('User login and logout flow', async () => {
    render(<App />);

    fireEvent.click(screen.getByText(/login/i));

    fireEvent.change(screen.getByLabelText(/email/i), { target: { value: 'test@example.com' } });
    fireEvent.change(screen.getByLabelText(/password/i), { target: { value: 'password' } });
    fireEvent.click(screen.getByText(/submit/i));

    expect(await screen.findByText(/logout/i)).toBeInTheDocument();

    fireEvent.click(screen.getByText(/logout/i));
    expect(screen.getByText(/login/i)).toBeInTheDocument();
});

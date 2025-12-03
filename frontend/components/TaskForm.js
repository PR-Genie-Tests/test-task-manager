import React, { useState } from 'react';

const TaskForm = ({ onSubmit, editingTask = null }) => {
    const [formData, setFormData] = useState({
        name: editingTask?.name || '',
        description: editingTask?.description || '',
        due_date: editingTask?.due_date || '',
        priority: editingTask?.priority || 3,
        assignee: editingTask?.assignee || ''
    });

    const handleSubmit = (e) => {
        e.preventDefault();
        onSubmit({ ...formData, id: editingTask?.id });
    };

    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value
        });
    };

    return (
        <form className="task-form" onSubmit={handleSubmit}>
            <div className="form-group">
                <label>Task Name</label>
                <input
                    type="text"
                    name="name"
                    value={formData.name}
                    onChange={handleChange}
                    required
                    maxLength="100"
                />
            </div>
            <div className="form-row">
                <div className="form-group">
                    <label>Priority</label>
                    <select name="priority" value={formData.priority} onChange={handleChange}>
                        <option value={1}>Low</option>
                        <option value={2}>Medium</option>
                        <option value={3}>High</option>
                        <option value={4}>Urgent</option>
                        <option value={5}>Critical</option>
                    </select>
                </div>
                <div className="form-group">
                    <label>Due Date</label>
                    <input
                        type="date"
                        name="due_date"
                        value={formData.due_date}
                        onChange={handleChange}
                    />
                </div>
            </div>
            <div className="form-group">
                <label>Description</label>
                <textarea
                    name="description"
                    value={formData.description}
                    onChange={handleChange}
                    rows="4"
                    maxLength="1000"
                />
            </div>
            <div className="form-group">
                <label>Assignee</label>
                <input
                    type="text"
                    name="assignee"
                    value={formData.assignee}
                    onChange={handleChange}
                />
            </div>
            <button type="submit" className="submit-btn">
                {editingTask ? 'Update Task' : 'Create Task'}
            </button>
        </form>
    );
};

export default TaskForm;

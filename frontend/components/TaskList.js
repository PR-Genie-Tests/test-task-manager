import React, { useState, useEffect } from 'react';

const TaskList = ({ tasks = [], onTaskClick }) => {
    const [filter, setFilter] = useState('all');
    const [sortBy, setSortBy] = useState('priority');
    
    const filteredTasks = tasks.filter(task => {
        if (filter === 'all') return true;
        return task.status === filter;
    }).sort((a, b) => {
        if (sortBy === 'priority') return b.priority - a.priority;
        return new Date(b.due_date) - new Date(a.due_date);
    });
    
    return (
        <div className="task-list-container">
            <div className="filters">
                <select value={filter} onChange={e => setFilter(e.target.value)}>
                    <option value="all">All Tasks</option>
                    <option value="pending">Pending</option>
                    <option value="completed">Completed</option>
                </select>
                <select value={sortBy} onChange={e => setSortBy(e.target.value)}>
                    <option value="priority">Priority</option>
                    <option value="due_date">Due Date</option>
                </select>
            </div>
            <div className="tasks-grid">
                {filteredTasks.map(task => (
                    <div key={task.id} className={`task-card priority-${task.priority}`} onClick={() => onTaskClick(task)}>
                        <h3>{task.name}</h3>
                        <p className="due-date">{task.due_date}</p>
                        <span className={`status ${task.status}`}>{task.status}</span>
                        <div className="priority-bar" style={{width: `${task.priority * 20}%`}}></div>
                    </div>
                ))}
            </div>
        </div>
    );
};

export default TaskList;

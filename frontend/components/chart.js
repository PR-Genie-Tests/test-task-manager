import React from 'react';

const TaskChart = ({ tasks, chartType = 'pie' }) => {
    const taskStats = {
        pending: tasks.filter(t => t.status === 'pending').length,
        completed: tasks.filter(t => t.status === 'completed').length,
        overdue: tasks.filter(t => new Date(t.due_date) < new Date() && t.status !== 'completed').length
    };

    const renderPieChart = () => {
        const total = Object.values(taskStats).reduce((a, b) => a + b, 0);
        return (
            <div className="pie-chart">
                {Object.entries(taskStats).map(([status, count]) => (
                    <div key={status} className={`slice ${status}`} style={{
                        '--slice-size': `${(count / total) * 100}%`
                    }}>
                        <span>{status}: {count}</span>
                    </div>
                ))}
            </div>
        );
    };

    const renderBarChart = () => (
        <div className="bar-chart">
            {Object.entries(taskStats).map(([status, count]) => (
                <div key={status} className="bar-container">
                    <div 
                        className={`bar ${status}`}
                        style={{ height: `${count * 20}px` }}
                    >
                        {count}
                    </div>
                    <span>{status}</span>
                </div>
            ))}
        </div>
    );

    return (
        <div className="task-chart">
            <h3>Task Status Overview</h3>
            {chartType === 'pie' ? renderPieChart() : renderBarChart()}
        </div>
    );
};

export default TaskChart;

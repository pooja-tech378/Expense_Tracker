document.addEventListener('DOMContentLoaded', () => {
    const ctx = document.getElementById('balanceChart');
    if (ctx && typeof chartData !== 'undefined') {
        new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: ['Income', 'Expenses'],
                datasets: [{
                    data: [chartData.totalIncome, chartData.totalExpense],
                    backgroundColor: [
                        'rgba(16, 185, 129, 0.8)', // Success green
                        'rgba(239, 68, 68, 0.8)'   // Danger red
                    ],
                    borderColor: [
                        'rgba(16, 185, 129, 1)',
                        'rgba(239, 68, 68, 1)'
                    ],
                    borderWidth: 1
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: {
                            color: document.body.classList.contains('dark-mode') ? '#f9fafb' : '#1f2937'
                        }
                    }
                }
            }
        });
    }
});

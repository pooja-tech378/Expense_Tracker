document.addEventListener('DOMContentLoaded', () => {
    // Theme Toggle
    const themeToggleBtn = document.getElementById('theme-toggle');
    const body = document.body;
    
    // Check local storage for theme
    if (localStorage.getItem('theme') === 'light') {
        body.classList.remove('dark-mode');
        themeToggleBtn.innerHTML = '<i class="fa-solid fa-moon"></i>';
    } else {
        body.classList.add('dark-mode');
        themeToggleBtn.innerHTML = '<i class="fa-solid fa-sun"></i>';
    }

    themeToggleBtn.addEventListener('click', () => {
        body.classList.toggle('dark-mode');
        if (body.classList.contains('dark-mode')) {
            localStorage.setItem('theme', 'dark');
            themeToggleBtn.innerHTML = '<i class="fa-solid fa-sun"></i>';
        } else {
            localStorage.setItem('theme', 'light');
            themeToggleBtn.innerHTML = '<i class="fa-solid fa-moon"></i>';
        }
    });

    // Mobile Menu
    const mobileMenuBtn = document.getElementById('mobile-menu-btn');
    const sidebar = document.querySelector('.sidebar');
    if (mobileMenuBtn && sidebar) {
        mobileMenuBtn.addEventListener('click', () => {
            sidebar.classList.toggle('open');
        });
    }

    // Close Alerts
    const closeAlertBtns = document.querySelectorAll('.close-alert');
    closeAlertBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            this.parentElement.style.display = 'none';
        });
    });

    // PDF Export
    const exportPdfBtn = document.getElementById('exportPdfBtn');
    if (exportPdfBtn) {
        exportPdfBtn.addEventListener('click', () => {
            const { jsPDF } = window.jspdf;
            const doc = new jsPDF();
            
            doc.text("Expense Report", 14, 15);
            
            doc.autoTable({
                html: '#expensesTable',
                startY: 25,
                theme: 'grid',
                styles: { fontSize: 10 },
                columns: [
                    { header: 'Date', dataKey: 'date' },
                    { header: 'Category', dataKey: 'category' },
                    { header: 'Description', dataKey: 'description' },
                    { header: 'Amount', dataKey: 'amount' }
                ],
                didParseCell: function(data) {
                    if(data.column.index === 4) {
                        data.cell.styles.halign = 'center';
                        data.cell.text = ''; // Clear actions column
                    }
                }
            });
            
            doc.save('expense_report.pdf');
        });
    }
});

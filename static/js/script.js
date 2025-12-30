/**
 * FinanceApp - script.js
 * "Otak" di sisi klien untuk interaktivitas dan grafik
 */

document.addEventListener('DOMContentLoaded', function() {
    
    // ==========================================
    // 1. LOGIKA GRAFIK (CHART.JS)
    // ==========================================
    const ctx = document.getElementById('financeChart');
    
    // Pastikan elemen canvas ada dan data tersedia dari dashboard.html
    if (ctx && typeof dataPemasukan !== 'undefined' && typeof dataPengeluaran !== 'undefined') {
        new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: ['Masuk', 'Keluar'],
                datasets: [{
                    data: [dataPemasukan, dataPengeluaran],
                    backgroundColor: [
                        '#10b981', // Hijau (Emerald-500)
                        '#ef4444'  // Merah (Red-500)
                    ],
                    borderWidth: 0,
                    hoverOffset: 10
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        display: false
                    },
                    tooltip: {
                        backgroundColor: 'rgba(0, 0, 0, 0.8)',
                        padding: 12,
                        titleFont: { size: 14 },
                        bodyFont: { size: 14 },
                        callbacks: {
                            label: function(context) {
                                let label = context.label || '';
                                if (label) label += ': ';
                                if (context.parsed !== null) {
                                    label += new Intl.NumberFormat('id-ID', { 
                                        style: 'currency', 
                                        currency: 'IDR',
                                        maximumFractionDigits: 0 
                                    }).format(context.parsed);
                                }
                                return label;
                            }
                        }
                    }
                },
                cutout: '75%' // Membuat tampilan donat lebih tipis dan modern
            }
        });
    }

    // ==========================================
    // 2. AUTO-HIDE NOTIFIKASI (FLASH MESSAGES)
    // ==========================================
    const alerts = document.querySelectorAll('.mb-6.p-4, .mb-4.p-4');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            alert.style.transition = "all 0.6s ease";
            alert.style.opacity = "0";
            alert.style.transform = "translateY(-10px)";
            setTimeout(() => alert.remove(), 600);
        }, 4000); // Pesan hilang setelah 4 detik
    });

    // ==========================================
    // 3. VALIDASI INPUT JUMLAH
    // ==========================================
    const amountInput = document.querySelector('input[name="amount"]');
    if (amountInput) {
        amountInput.addEventListener('input', function() {
            if (this.value < 0) {
                this.value = 0;
                // Menggunakan toast atau alert sederhana
                console.warn("Input negatif dicegah.");
            }
        });
    }

    // ==========================================
    // 4. EFEK FOKUS OTOMATIS
    // ==========================================
    const descInput = document.querySelector('input[name="description"]');
    if (descInput && window.location.pathname === '/') {
        // Hanya fokus otomatis jika berada di dashboard
        descInput.focus();
    }

    console.log("FinanceApp: Sistem JavaScript siap digunakan!");
});

// ==========================================
// 5. FUNGSI KONFIRMASI LOGOUT
// ==========================================
function confirmLogout(event) {
    if (!confirm("Apakah Anda yakin ingin keluar dari akun?")) {
        event.preventDefault();
    }
}
import numpy as np
import pandas as pd
import scipy.stats as stats

class DataGenerator:
    """Class yang bertugas sebagai 'pabrik data' untuk mensimulasikan data mentah di memori"""
    
    @staticmethod
    def generate_binomial_data(sample_size, p_rate):
        """Menghasilkan data diskret 0 dan 1 (Contoh: Klik atau Tidak, Beli atau Tidak)"""
        # Menggunakan distribusi binomial/bernoulli
        return np.random.binomial(1, p_rate, sample_size)

    @staticmethod
    def generate_normal_data(sample_size, mean_value, std_dev=30000):
        """Menghasilkan data kontinu (Contoh: Nilai nominal uang belanja pelanggan)"""
        # Menggunakan distribusi normal/gaussian, nilai minus diubah ke batas minimum 10000
        data = np.random.normal(loc=mean_value, scale=std_dev, size=sample_size)
        return np.clip(data, 10000, None)


class ABTestEvaluator:
    """Class murni OOP untuk menangani pengujian hipotesis statistik A/B Testing"""
    def __init__(self, alpha=0.05):
        self.alpha = alpha  # Batas toleransi kesalahan standar industri (5%)

    def analyze_proportion(self, data_control, data_treat):
        """Uji Statistik Z-Test untuk Dua Proporsi Independen (Conversion Rate / CTR)"""
        n_control = len(data_control)
        n_treat = len(data_treat)
        
        success_control = np.sum(data_control)
        success_treat = np.sum(data_treat)
        
        p_control = success_control / n_control
        p_treat = success_treat / n_treat
        
        # Proporsi gabungan (pooled proportion)
        p_combined = (success_control + success_treat) / (n_control + n_treat)
        
        # Hitung standard error dan Z-statistic
        se = np.sqrt(p_combined * (1 - p_combined) * (1/n_control + 1/n_treat))
        z_stat = (p_treat - p_control) / se
        
        # Hitung p-value (Two-tailed test)
        p_value = 2 * (1 - stats.norm.cdf(abs(z_stat)))
        
        uplift = ((p_treat - p_control) / p_control) * 100 if p_control > 0 else 0
        
        return {
            "control_metric": round(p_control * 100, 2),
            "treatment_metric": round(p_treat * 100, 2),
            "uplift": round(uplift, 2),
            "statistic_value": round(z_stat, 4),
            "p_value": round(p_value, 6),
            "is_significant": p_value < self.alpha
        }

    def analyze_means(self, data_control, data_treat):
        """Uji Statistik Welch's t-Test untuk Dua Sampel Independen (Average Revenue / AOV)"""
        mean_control = np.mean(data_control)
        mean_treat = np.mean(data_treat)
        
        # Welch's t-test (equal_var=False karena varians grup eksperimen biasanya berbeda)
        t_stat, p_value = stats.ttest_ind(data_treat, data_control, equal_var=False)
        
        uplift = ((mean_treat - mean_control) / mean_control) * 100 if mean_control > 0 else 0
        
        return {
            "control_metric": round(mean_control, 2),
            "treatment_metric": round(mean_treat, 2),
            "uplift": round(uplift, 2),
            "statistic_value": round(t_stat, 4),
            "p_value": round(p_value, 6),
            "is_significant": p_value < self.alpha
        }
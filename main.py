import math
import random
from typing import Dict, Any, List, Tuple, Optional


class LandslidePredictor:
    def __init__(self):
        # Soil and slope physical defaults for North-East Region (NER)
        self.default_cohesion = 15.0       # c' effective cohesion in kPa
        self.default_friction_angle = 30.0 # phi' friction angle in degrees
        self.default_soil_weight = 19.0     # gamma soil unit weight in kN/m^3
        self.default_water_weight = 9.81    # gamma_w water unit weight in kN/m^3
        self.default_slip_depth = 2.0       # z depth in meters

    # 1. Poisson Model (Temporal Risk): P(N >= 1) = [1 - e^(-lambda * t)] * 100
    def calculate_poisson_temporal_risk(self, historical_landslides: float, time_period_years: float = 1.0) -> float:
        lam = max(0.05, historical_landslides / 10.0) # lambda = annual mean rate
        temporal_prob = (1.0 - math.exp(-lam * time_period_years)) * 100.0
        return min(100.0, max(0.0, temporal_prob))

    # 2. Frequency Ratio Model (Spatial Risk): FR = (Ni / N) / (Ai / A)
    def calculate_frequency_ratio_spatial(self, slope_deg: float, elevation_m: float, historical_landslides: float) -> Tuple[float, float]:
        fr_slope = 2.45 if slope_deg > 35 else (1.60 if slope_deg > 25 else (0.95 if slope_deg > 15 else 0.35))
        fr_elev = 1.80 if elevation_m > 1500 else (1.35 if elevation_m > 800 else 0.70)
        
        fr_total = (fr_slope * 0.65) + (fr_elev * 0.35)
        spatial_prob_ps = min(1.0, fr_total / 2.5)
        return fr_total, spatial_prob_ps

    # 3. Factor of Safety Infinite Slope (Engineering Risk)
    def calculate_factor_of_safety(
        self,
        slope_deg: float,
        soil_moisture_pct: float,
        rainfall_mm_hr: float,
        cohesion_kpa: Optional[float] = None,
        friction_deg: Optional[float] = None
    ) -> float:
        c_prime = cohesion_kpa if cohesion_kpa is not None else self.default_cohesion
        phi_prime_deg = friction_deg if friction_deg is not None else self.default_friction_angle
        gamma = self.default_soil_weight
        gamma_w = self.default_water_weight
        z = self.default_slip_depth

        beta = math.radians(max(1.0, min(89.0, slope_deg)))
        phi_prime = math.radians(max(1.0, min(80.0, phi_prime_deg)))

        # Groundwater ratio m (0.0 to 1.0)
        m_base = soil_moisture_pct / 100.0
        m_rain_effect = min(0.5, (rainfall_mm_hr / 200.0))
        m = min(1.0, max(0.0, m_base + m_rain_effect))

        resisting = c_prime + (gamma - (m * gamma_w)) * z * (math.cos(beta) ** 2) * math.tan(phi_prime)
        driving = gamma * z * math.sin(beta) * math.cos(beta)

        if driving <= 0.0001:
            return 5.0

        return round(resisting / driving, 3)

    # 4. Monte Carlo Reliability Analysis (Probability of Failure)
    def run_monte_carlo_reliability(self, slope_deg: float, soil_moisture_pct: float, rainfall_mm_hr: float, num_simulations: int = 1500) -> float:
        failures = 0
        for _ in range(num_simulations):
            c_sample = max(2.0, random.gauss(self.default_cohesion, 3.0))
            phi_sample = max(10.0, random.gauss(self.default_friction_angle, 4.0))
            slope_sample = max(5.0, random.gauss(slope_deg, 2.0))
            moisture_sample = max(10.0, min(100.0, random.gauss(soil_moisture_pct, 5.0)))

            fs = self.calculate_factor_of_safety(
                slope_deg=slope_sample,
                soil_moisture_pct=moisture_sample,
                rainfall_mm_hr=rainfall_mm_hr,
                cohesion_kpa=c_sample,
                friction_deg=phi_sample
            )
            if fs <= 1.0:
                failures += 1

        return round((failures / num_simulations) * 100.0, 1)

    # 5. Multiplicative Total Hazard Model: LH = Ps x Pt x Pm
    def calculate_total_hazard_multiplicative(self, ps: float, pt: float, pm: float) -> float:
        pt_norm = pt / 100.0 if pt > 1.0 else pt
        pm_norm = pm / 100.0 if pm > 1.0 else pm
        return round((ps * pt_norm * pm_norm) * 100.0, 1)

    # Main Analysis Function
    def analyze_risk(self, params: Dict[str, Any]) -> Dict[str, Any]:
        rainfall = float(params.get("rainfall", 180.0))
        soil_moisture = float(params.get("soil_moisture", 72.0))
        slope = float(params.get("slope", 38.0))
        elevation = float(params.get("elevation", 1200.0))
        historical_landslides = float(params.get("historical_landslides", 8.0))

        pt = self.calculate_poisson_temporal_risk(historical_landslides)
        fr_total, ps = self.calculate_frequency_ratio_spatial(slope, elevation, historical_landslides)
        fs = self.calculate_factor_of_safety(slope, soil_moisture, rainfall)
        mc_failure_pct = self.run_monte_carlo_reliability(slope, soil_moisture, rainfall)

        # Risk Score Calculation (0-100 scale)
        fs_penalty = max(0.0, (1.5 - fs) * 45.0)
        rain_factor = (rainfall / 200.0) * 25.0
        moist_factor = (soil_moisture / 100.0) * 15.0
        slope_factor = (slope / 50.0) * 15.0

        raw_score = fs_penalty + rain_factor + moist_factor + slope_factor
        risk_score = min(99, max(5, int(round(raw_score))))

        if risk_score >= 75 or fs <= 1.0:
            risk_level, emoji, badge_color = "HIGH RISK", "🔴", "red"
        elif risk_score >= 50:
            risk_level, emoji, badge_color = "ELEVATED RISK", "🟠", "orange"
        elif risk_score >= 30:
            risk_level, emoji, badge_color = "MODERATE RISK", "🟡", "yellow"
        else:
            risk_level, emoji, badge_color = "LOW RISK", "🟢", "green"

        reasons = []
        if rainfall >= 150: reasons.append(f"Extremely high rainfall intensity ({rainfall} mm/hr)")
        if soil_moisture >= 70: reasons.append(f"Critical soil moisture saturation ({soil_moisture}%)")
        if slope >= 35: reasons.append(f"Steep terrain slope ({slope}°)")
        if elevation >= 1000: reasons.append(f"High elevation ({elevation} m)")
        if fs <= 1.0: reasons.append(f"Factor of Safety FS ({fs}) <= 1.0 (Failure threshold)")

        return {
            "risk_score": risk_score,
            "max_score": 100,
            "risk_level": risk_level,
            "emoji": emoji,
            "badge_color": badge_color,
            "reasons": reasons,
            "engineering_metrics": {
                "factor_of_safety_fs": fs,
                "poisson_temporal_prob_pct": round(pt, 1),
                "frequency_ratio": round(fr_total, 2),
                "spatial_prob_ps": round(ps, 2),
                "monte_carlo_failure_pct": mc_failure_pct
            }
        }
# Test Execution Block
if __name__ == "__main__":
    predictor = LandslidePredictor()
    test_params = {
        "rainfall": 180.0,
        "soil_moisture": 72.0,
        "slope": 38.0,
        "elevation": 1200.0,
        "historical_landslides": 8.0
    }
    result = predictor.analyze_risk(test_params)
    print("Risk Analysis Result:")
    print(result)
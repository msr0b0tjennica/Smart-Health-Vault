import uuid
from typing import Dict, List, Optional

class InsuranceManager:
    def __init__(self):
        self.plans: Dict[str, Dict] = {}
        self.applications: Dict[str, Dict] = {}
        self.policies: Dict[str, Dict] = {}
        self.claims: Dict[str, Dict] = {}
        self._seed_demo_plans()

    def _seed_demo_plans(self):
        demo = [
            {
                "id": "plan_basic",
                "insurer": "SVH Insurance Co",
                "name": "Health Basic",
                "sum_insured_min": 200000,
                "sum_insured_max": 500000,
                "premium_min": 6000.0,
                "premium_max": 12000.0,
                "deductible": 0,
                "riders": ["maternity", "opd"],
                "eligibility": "18-65 years",
                "exclusions": ["cosmetic"]
            },
            {
                "id": "plan_premium",
                "insurer": "SVH Insurance Co",
                "name": "Health Premium",
                "sum_insured_min": 500000,
                "sum_insured_max": 2000000,
                "premium_min": 15000.0,
                "premium_max": 45000.0,
                "deductible": 0,
                "riders": ["maternity", "critical_illness"],
                "eligibility": "18-70 years",
                "exclusions": ["preexisting_waiting_period"]
            },
        ]
        for p in demo:
            self.plans[p["id"]] = p

    # Plans & recommendations
    def list_plans(self, filters: Dict) -> List[Dict]:
        items = list(self.plans.values())
        insurer = filters.get("insurer")
        min_cov = filters.get("min_coverage")
        max_prem = filters.get("max_premium")
        deductible = filters.get("deductible")
        rider = filters.get("rider")
        if insurer:
            items = [p for p in items if p.get("insurer") == insurer]
        if min_cov:
            items = [p for p in items if p.get("sum_insured_max", 0) >= min_cov]
        if max_prem:
            items = [p for p in items if p.get("premium_min", 0) <= max_prem]
        if deductible is not None:
            items = [p for p in items if (p.get("deductible") or 0) <= deductible]
        if rider:
            items = [p for p in items if rider in (p.get("riders") or [])]
        return items

    def recommend(self, req: Dict) -> Dict:
        # Placeholder AI ranking: sort by premium_min and basic matching on budget
        budget = req.get("budget")
        items = list(self.plans.values())
        items.sort(key=lambda p: p.get("premium_min", 0))
        if budget:
            items = [p for p in items if p.get("premium_min", 0) <= budget]
        return {"recommendations": items[:10], "explain": {"criterion": "lowest premium_min within budget"}}

    def get_quotes(self, req: Dict) -> List[Dict]:
        # Placeholder quotes: derive from plan ranges and member count
        members = req.get("members") or []
        sum_insured = req.get("sum_insured")
        quotes = []
        for p in self.plans.values():
            base = p.get("premium_min", 0)
            factor = max(1, len(members))
            si_factor = (sum_insured or p.get("sum_insured_min", 1)) / (p.get("sum_insured_min", 1))
            premium = round(base * factor * si_factor, 2)
            quotes.append({"plan_id": p["id"], "plan_name": p["name"], "premium": premium})
        return quotes

    def compare(self, plan_ids: List[str]) -> List[Dict]:
        return [self.plans[i] for i in plan_ids if i in self.plans]

    # Applications
    def create_application(self, data: Dict) -> Dict:
        app_id = str(uuid.uuid4())
        rec = {"id": app_id, **data, "status": "submitted", "provider_ref": f"prov-{app_id[:8]}"}
        self.applications[app_id] = rec
        return rec

    def get_application(self, app_id: str) -> Optional[Dict]:
        return self.applications.get(app_id)

    def add_application_doc(self, app_id: str, data: Dict) -> Dict:
        if app_id not in self.applications:
            return {"error": "not_found"}
        docs = self.applications[app_id].setdefault("documents", [])
        docs.append(data)
        return {"id": app_id, "documents": docs}

    def webhook(self, provider: str, event_type: str, payload: Dict) -> Dict:
        # Idempotency and signature checks omitted in stub
        app_id = payload.get("application_id")
        status = payload.get("status")
        if app_id and app_id in self.applications and status:
            self.applications[app_id]["status"] = status
            # If approved, create policy stub
            if status == "approved":
                pol_id = str(uuid.uuid4())
                pol = {
                    "id": pol_id,
                    "user_id": self.applications[app_id]["user_id"],
                    "plan_id": self.applications[app_id]["plan_id"],
                    "policy_no": f"POL-{pol_id[:8]}",
                    "status": "active",
                }
                self.policies[pol_id] = pol
                return {"updated": app_id, "policy_created": pol}
        return {"ok": True}

    # Policies
    def list_policies(self, user_id: Optional[str]) -> List[Dict]:
        items = list(self.policies.values())
        if user_id:
            items = [p for p in items if p.get("user_id") == user_id]
        return items

    def get_policy(self, policy_id: str) -> Optional[Dict]:
        return self.policies.get(policy_id)

    def renew_policy(self, policy_id: str) -> Dict:
        if policy_id not in self.policies:
            return {"error": "not_found"}
        # Stub: return a payment link placeholder
        return {"policy_id": policy_id, "payment_link": f"https://pay.example.com/{policy_id}"}

    # Claims (future)
    def create_claim(self, data: Dict) -> Dict:
        cid = str(uuid.uuid4())
        rec = {"id": cid, **data, "status": "initiated", "provider_ref": f"claim-{cid[:8]}"}
        self.claims[cid] = rec
        return rec

    def get_claim(self, claim_id: str) -> Optional[Dict]:
        return self.claims.get(claim_id)

    def add_claim_doc(self, claim_id: str, data: Dict) -> Dict:
        if claim_id not in self.claims:
            return {"error": "not_found"}
        docs = self.claims[claim_id].setdefault("documents", [])
        docs.append(data)
        return {"id": claim_id, "documents": docs}

"""Trava o catálogo de planos na oferta pública da ARK Studio.

Regressão de 16/12/2026: PLAN_CATALOG tinha planos legados "enterprise" e
"vip" a R$ 279/mês, aceitos pelo checkout e pelas APIs, abaixo do plano de
entrada. Enterprise é apenas "sob consulta" via contato comercial.
"""

from services import settings


def test_legacy_plans_are_not_in_catalog():
    assert "enterprise" not in settings.PLAN_CATALOG
    assert "vip" not in settings.PLAN_CATALOG


def test_no_paid_plan_below_entry_price():
    paid = [
        plan
        for plan in settings.PLAN_CATALOG.values()
        if plan["price_brl_month"] > 0
    ]
    assert paid, "catálogo deveria ter planos pagos"
    assert all(plan["price_brl_month"] >= 697 for plan in paid)


def test_public_offer_prices_are_unchanged():
    starter = settings.PLAN_CATALOG["starter"]
    assert starter["price_brl_month"] == 697
    assert starter["setup_fee_brl"] == 2497

    pro = settings.PLAN_CATALOG["pro"]
    assert pro["price_brl_month"] == 1197
    assert pro["setup_fee_brl"] == 3997

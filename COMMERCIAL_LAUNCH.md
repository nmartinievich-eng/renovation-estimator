# ROSA Renovation Estimator — commercial launch candidate

This branch is a staging candidate. The existing published site and default branch are unchanged.

## Candidate files
- `pro.html`: expanded multi-area estimator with separate material/labor lines, project-level pricing, CSV export and print-to-PDF.
- `sales.html`: multilingual product presentation. It deliberately does not collect payment.
- `index.html`: existing basic calculator, unchanged in this branch.

## Important product limitations
- Currency selector changes display formatting only. It does not convert exchange rates; users must enter all amounts in the selected currency.
- Tax is user-entered and is not tax advice.
- Calculations are estimates and require validation against real projects.
- No payment provider, checkout URL, account, analytics, server storage or automatic digital delivery is configured.
- The proposed €19.90 price is a test price, not a confirmed market price.

## Before publishing the candidate
1. Test representative projects and verify calculations independently.
2. Test all three languages, currencies, adding/removing work areas, empty/negative values, CSV export and print-to-PDF.
3. Review the product claims and legal notices.
4. Create the seller account and product in a payment/digital-delivery platform.
5. Configure a real checkout and test purchase/refund/delivery flow.
6. Only then add the verified checkout URL to the sales page and publish after review.

## Suggested manual calculation check
One area: 4 m × 5 m; material allowance 10%; material rate €18/m²; labor 0.8 hours/m² at €25/hour; other area costs €0; fixed transport €40; contingency 5%; gross margin 20%; tax 22%.
Expected intermediate values:
- Area: 20 m²
- Material quantity: 22 m²
- Materials: €396
- Labor: €400
- Direct costs including transport: €836
- Contingency: €41.80
- Cost with contingency: €877.80
- Net selling price: €1,097.25
- Gross profit: €219.45
- Tax: €241.395
- Final price: €1,338.645 (display rounded to €1,338.65)

Do not treat this as production-ready until tests and checkout are completed.

# ROSA Renovation Estimator Pro — Pre-release Test Checklist

Status: NOT YET RUNTIME-VERIFIED. This document is a test plan, not a claim that the tests have passed.

## Calculation acceptance test
Input:
- One area: 4 m × 5 m
- Material allowance: 10%
- Material rate: €18/m²
- Labour: 0.8 hours/m² at €25/hour
- Other area costs: €0
- Project fixed costs: €40
- Contingency: 5%
- Target gross margin: 20%
- Tax: 22%

Expected:
- Area: 20 m²
- Material quantity: 22 m²
- Materials: €396.00
- Labour: €400.00
- Direct costs including fixed costs: €836.00
- Contingency: €41.80
- Cost with contingency: €877.80
- Selling price before tax: €1,097.25
- Gross profit: €219.45
- Tax: €241.395
- Final price: €1,338.645, displayed as €1,338.65

## Required browser checks
- [ ] Calculation acceptance test matches all expected values.
- [ ] Add at least three work areas and remove one.
- [ ] Check that the last remaining work area cannot be removed.
- [ ] Verify all labels and disclaimers in English, Italian and Ukrainian.
- [ ] Verify EUR, USD and GBP display formatting; confirm there is no exchange-rate conversion.
- [ ] Verify zero values and reject negative values.
- [ ] Verify zero width/length and margin of 100% are rejected with a visible error.
- [ ] Verify CSV download opens correctly in a spreadsheet and contains expected totals.
- [ ] Verify Print / Save PDF produces a readable estimate.
- [ ] Verify reset returns all inputs to their defaults.
- [ ] Test in current Chrome/Edge, Firefox and Safari where available.
- [ ] Confirm no project/client data is sent over the network.

## Release gate
Do not advertise this as fully tested or sell it as a production-ready estimating system until the browser checks are completed. Do not connect checkout until the actual downloadable product package has been reviewed and tested.

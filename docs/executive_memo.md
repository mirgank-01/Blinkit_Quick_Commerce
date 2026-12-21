# Executive Memo

**To:** Regional Operations Director
**From:** Operations Analytics
**Date:** 21 December 2026

## The problem

The share of orders delivered in 10 minutes or less is 77.9025% across 8734 clean orders in four weeks (synthetic data for Mumbai and Bengaluru). One city-wide average does not say where the promise breaks, and you can fund three fixes.

## The challenge

The raw extract had 60 duplicate rows, 266 blank delivery times, 23 impossible delivery times and 42 impossible distances, so we cleaned it before any diagnosis. Two cautions apply. The three worst cells were picked because they looked worst, so the p-value (below 0.0001) overstates the evidence. The model shows correlation only: riders per order and evening moved together (-0.9607), so the cause of evening slowness is unknown.

## The resolution

Three cells break the promise: Andheri in the evening (8.2627% on time), Koramangala in the evening (30.5785%) and Whitefield at lunch (51.4986%). We recommend, in this order:

1. Evening rider capacity: about 7017.7456 minutes saved over four weeks.
2. Fruits and vegetables picking: about 2960.5123 minutes saved.
3. Shorter radius (0.5 km): about 9028.5037 minutes saved, the largest total, but it needs new dark stores, so it comes third.

**Caveat:** Andheri is 0.9345 minutes slower than the model predicts, so something specific to Andheri is missing, cause unknown, and the real saving may differ. Whitefield at lunch is not covered by any of the three fixes. Fix costs in INR are not in this data.

**Next step:** the Last-Mile Delivery Manager starts a four-week randomised test of extra evening riders in Andheri and Koramangala stores by 11 January 2027 and reports the on-time rate by 12 February 2027.

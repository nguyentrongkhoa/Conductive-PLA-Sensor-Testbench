---
topic: Bonding the DMS and electrical contacting
date: 2026-11-17
tags:
  - forschungsprojekt
  - fertigung
---
# Kontaktierung und Kleben
Back to [[Home]] · Related: [[Implementation]], [[Bestellung]], risk R1 in [[Projektplanung]]

## Bonding the DMS to the carrier
**Use**
- **Loctite EA 3430 (2K epoxy, 5 min)** – main adhesive. Stiff, little creep, electrically insulating. Apply a **thin** layer and let it cure at room temperature.
- **Loctite 401 (cyanoacrylate)** – quick pre-tests. Closest to the HBK Z70 strain-gauge glue used by Chadda et al. (cures in ~1 min under thumb pressure).

**Avoid**
- Solvent-based glues (e.g. UHU Alleskleber): they dissolve PLA and change the resistance.
- Hot glue and double-sided tape: they **creep**, so the gauge doesn't follow the strain.

**Procedure (after Chadda et al.)**
1. Sand the bonding area on the carrier lightly (and the underside of the DMS substrate).
2. Clean with a solvent that doesn't attack PLA; Chadda used acetone, but **test on a scrap part first**, since acetone can soften some PLA blends. Isopropanol is the safe alternative.
3. Position the DMS with a printed **alignment jig** or alignment marks on the carrier (requirement 12.5: reproducible positioning). A clip-on jig is described in [[Implementation#5. Bonding jig]].
4. Thin adhesive layer, press with a flat silicone pad / thumb pressure, no adhesive on the pads.
5. Cure fully (EA 3430: handling time a few minutes, full strength much later – check datasheet) before loading.

## Electrical contacting – options to test (risk R1)
| Method | Source | Notes |
|---|---|---|
| **Copper wire melted into the pad** with a soldering iron | Chadda – *3D-Printed Strain Gauges Based on Conductive Filament for Experimental Stress Analysis*; Gooding – *3D Printed Strain Gauge Geometry and Orientation for Embedded Sensing* (24 AWG, heated wire ends pushed into the tabs) | simple, low resistance; heat can deform a thin pad → use the thicker pad zone |
| **Thermal bonding with conductive PLA** (iron ≈ 350 °C, wire fused into pad with extra Protopasta) | Jasper – *Research and development of 3D printed strain sensors for structural state and health monitoring* | most stable and repeatable in that thesis |
| Conductive thread wound around the terminal + hot glue | Elgeneidy – *Directly Printable Flexible Strain Sensors for Bending and Contact Feedback of Soft Actuators*; planned in AP 3 | flexible; hot glue only for strain relief, not on the gauge |
| Metal pins pressed/melted into the pad | AP 3; Minetola – *A preliminary study on multi-material fused filament fabrication of an embedded strain gauge for low-cost real-time monitoring of part strain* | pins can tear out pieces of the pad when removed |
| Copper tape on the pad | old idea | **unstable** in Jasper (*Research and development of 3D printed strain sensors for structural state and health monitoring*) (micro-movements between wire and tape) |
| Spring contacts / clamp in the stand | idea for requirement 12.3 (no soldering) | needs a defined contact force; check contact resistance drift |

**Acceptance:** contact resistance ≤ 5 % of R0 (requirement 6.2) and stable within ±0.1 % over 30 min → measure in **4-wire** mode (separate current and sense wires on each pad).

## Strain relief
- Fix the wires on the **grip zone** of the carrier (glue or cable tie), so cable forces don't pull on the pads.
- Route both wires to the same side; in the proposed DMS both pads sit at one end for that reason.

## Test plan for contacts
Do this before M4 (26.11.2026).
1. Print 3 contact coupons per method: a strip of Protopasta 30 × 4 × 0.3 mm with a pad at each end.
2. Make the contacts, measure 4-wire resistance (R_total) and 2-wire resistance → difference = contact + wire.
3. Repeat after 1 h, after 10 bending cycles by hand and the next day.
4. Pick the method with the lowest and most stable contact resistance.

## Literature review: contacting conductive PLA
Summary of what the papers in `literature/` do (details per paper in [[Literatur]]). Checked against the PDFs on 2026-12-06.

| Method | Who | What they report |
|---|---|---|
| **Copper wire melted into the pad** with a soldering iron | Chadda (TU Darmstadt) – *3D-Printed Strain Gauges Based on Conductive Filament for Experimental Stress Analysis*; Gooding – *3D Printed Strain Gauge Geometry and Orientation for Embedded Sensing* (24 AWG, heated wire ends pushed into the tabs) | Standard in the closest papers. Works because the iron melts the PLA matrix around the wire. No normal solder joint. |
| **Same, with extra conductive filament** (iron ≈ 350 °C) | Jasper (thesis, KTU) – *Research and development of 3D printed strain sensors for structural state and health monitoring* | Fused interface gave **stable and repeatable** resistance. Best result of the methods compared there. |
| **Melted-in wires vs. silver lacquer vs. solder vs. panel sockets** | Werkle et al. (Stuttgart) – *Additive manufacturing of sensors – printing of conductor paths in loaded structures* | Silver lacquer fine for **short-term** multimeter checks, **not permanent**. Melted-in wires gave more stable values (contact resistivity about the same as lacquer, 0.128 vs. 0.121 Ωm). Contact type decides whether the signal is noisy or stable. |
| **Silver paint** between pad and lead wire | Maurizi 2019 – *Dynamic Measurements Using FDM 3D-Printed Embedded Strain Sensors* | Used to lower contact resistance. Contacts placed in the **zero-strain zone** (cantilever set-up). |
| **Silver paste on pad + copper adhesive with soldered wire** | Stano et al. 2024 – *Effect of Process Parameters in Additively Manufactured Sensors prepared via Material Extrusion Processes* | Used for DoE resistance measurements, to remove the pad/alligator-clip contact from the result. |
| **Conductive epoxy** (Chemtronics CW2400, cured 5 h at 50 °C), two wires per pad | Rossetti et al. – *Aerosol Jet Printed and Photonically Cured Sensors Embedded in 3D Printed Smart Orthoses – A Preliminary Study* | Low-temperature cure, so PLA is safe. 4-wire measurement because R0 was only 26–75 Ω. |
| **Metal pin pressed into a printed void** | Minetola 2024 – *A preliminary study on multi-material fused filament fabrication of an embedded strain gauge for low-cost real-time monitoring of part strain* | A ≈ 2 mm gap in the last layer is the seat for the pin at the wire end. |
| **Conductive thread** wound around the terminal, fixed with hot glue | Elgeneidy 2018 – *Directly Printable Flexible Strain Sensors for Bending and Contact Feedback of Soft Actuators* | Their conductive PLA "cannot be soldered directly". **Metal clamps were unstable** (reading oscillated when wires moved, clamps damaged the thin tracks). Thread fixed it. |
| **Copper adhesive tape** | Jasper – *Research and development of 3D printed strain sensors for structural state and health monitoring* | **Unstable**: micro-movements between wire and tape. |
| Clamped between copper plates | Hashemi Sanatgar et al. 2022 – *Piezoresistive Properties of 3D-Printed Polylactic Acid (PLA) Nanocomposites* | Only for bulk compression samples, not relevant for us. Useful point: contact resistance R_c adds in series with the bulk resistance. |

### Takeaways
- **Stability matters more than absolute value.** Several papers say the same: the method decides whether the signal is stable or noisy (Werkle, Jasper, Elgeneidy).
- **Melting the wire into the pad** is what the most relevant papers use (Chadda, Gooding, Jasper). My earlier assumption that heat is a problem is only true for a normal solder joint; here the pad is *meant* to melt. Use the thicker pad zone and a controlled iron temperature (Jasper: ≈ 350 °C), and test on a scrap pad first.
- **Silver lacquer or epoxy** is good for quick tests. Werkle says lacquer is not for permanent use; only the epoxy variant (Rossetti) was cured and used for longer tests.
- **Clamps and tape are the weak options** in the papers (Elgeneidy, Jasper). If we use a screw clamp, test drift first (see test plan above).
- **Strain relief is needed** (Elgeneidy: wire movement disturbed thin tracks). Keep the contacts outside the strained zone (Maurizi).
- **2-wire vs. 4-wire:** with R0 in the tens of kΩ, wire and contact resistance of a few Ω are small. Rossetti needed 4-wire only because R0 was 26–75 Ω; Lanzolla (*Additive Manufacturing for Sensors: Piezoresistive Strain Gauge with Temperature Compensation*) used 2-wire because their sensors are high-ohmic. The 4-wire check in the test plan above is still useful once to measure the contact resistance itself.
- Not in our folder but cited in Stano et al. 2024: Dijkshoorn et al. 2022, *Mechanical interlocking for connecting electrical wires to flexible, FDM, 3D-printed conductors* (FLEPS 2022). Worth fetching.

### Implication for the test plan
Add to the coupon test: (1) wire melted into pad, (2) wire melted in with extra Protopasta, (3) silver epoxy/paint on pad, (4) screw clamp with wide pad as reference. Drop copper tape as a main option.

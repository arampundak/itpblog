HeadBase_SubAssy.step  (units mm, SDK head frame: +X forward/face, +Y robot's left, +Z up)

Components
- Bottom_Head_STOCK_faceted      Pollen's mesh turned into a closed solid (faceted). Volume matches mesh exactly.
                                 Do not edit. Use as reference / for interference checks.
- Head_PCB_PLACEHOLDER_...       1.6 mm board, 41 x 98 mm, sitting on the standoff tops (z 24.9 to 26.5).
                                 OUTLINE IS A GUESS (no PCB model is published). Hole positions are reliable.
                                 Measure the real board and redraw it.
- Screws_M2p5x8_PCB_x4           heads on top of the PCB, shanks into the standoffs.
- Screws_M2p5x8_BackHead_x2      come up from below, head seated at z 14.4 in the Bottom Head pocket.

Reliable numbers (circle fits on the mesh, clean round values)
- PCB standoffs: (13, +44), (13, -44), (-18, +26), (-18, -26). OD 6.0, pilot 2.2, top face z 24.9.
  => hole spacing 31 mm in X; 88 mm (front pair) and 52 mm (rear pair) in Y.
- Back-head screw axes: (-24.7, +25.0), (-24.7, -25.0), vertical.
  Bottom Head: head pocket D4.9 from below up to z 14.4, clearance D2.6 from z 14.4 to 15.5 (top face).
  An 8 mm screw seated at z 14.4 reaches z 22.4 -> your boss needs ~7.5 mm of thread above z 15.5.
  (The stock back-shell boss is only ~4.5 mm tall: check the real screw length on the robot.)

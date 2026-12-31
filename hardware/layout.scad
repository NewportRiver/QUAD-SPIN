// SPDX-License-Identifier: CERN-OHL-S-2.0
// Packaging study only; not fabrication-ready
$fn=100;
color("gray") translate([-280,-280,-20]) cube([560,560,20]);
color("silver") cylinder(d=460,h=12);
for(x=[-82,82]) for(y=[-82,82])
 color("black") translate([x,y,12]) cylinder(d=150,h=12);

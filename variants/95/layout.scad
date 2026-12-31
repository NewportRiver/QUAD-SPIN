// SPDX-License-Identifier: CERN-OHL-S-2.0
// Packaging only; tonearms and transmission not modeled.
$fn=100;
color("silver") translate([-370,-370,-20]) cube([740,740,20]);
color("gray") cylinder(d=620,h=12);
for(x=[-125,125]) for(y=[-125,125]) {
 color("black") translate([x,y,12]) cylinder(d=178,h=10);
 color("silver") translate([x,y,22]) cylinder(d=7,h=5);
}
color("silver") translate([0,0,12]) cylinder(d=65,h=35);

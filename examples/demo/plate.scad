$fn=128;
difference(){
 cube([120,80,6]);
 translate([10,10,-1]) cylinder(h=8,r=3);
 translate([110,10,-1]) cylinder(h=8,r=3);
 translate([10,70,-1]) cylinder(h=8,r=3);
 translate([110,70,-1]) cylinder(h=8,r=3);
 translate([35,40,-1]) cylinder(h=8,r=20);
 translate([85,40,-1]) cylinder(h=8,r=20);
}

use serde::Deserialize;
use std::f64::consts::PI;
#[derive(Deserialize)]
#[serde(deny_unknown_fields)]
struct Plan {
    holes: Vec<[f64; 3]>,
}

pub const MOUNTS: [[f64; 3]; 4] = [
    [10., 10., 3.],
    [110., 10., 3.],
    [10., 70., 3.],
    [110., 70., 3.],
];
pub fn build(input: &str) -> Result<serde_json::Value, String> {
    let p: Plan = serde_json::from_str(input).map_err(|e| e.to_string())?;
    if !(1..=12).contains(&p.holes.len()) {
        return Err("expected 1 to 12 holes".into());
    }
    let mut all = MOUNTS.to_vec();
    let mut removed = 0.;
    for (i, &[x, y, r]) in p.holes.iter().enumerate() {
        if !(2.0..=25.0).contains(&r) {
            return Err(format!("hole {i}: radius outside 2..25 mm"));
        }
        if x.min(120. - x).min(y).min(80. - y) < r + 4. {
            return Err(format!("hole {i}: edge clearance below 4 mm"));
        }
        for &[a, b, s] in &all {
            if (x - a).hypot(y - b) < r + s + 4. {
                return Err(format!("hole {i}: less than 4 mm from hole at ({a},{b})"));
            }
        }
        removed += PI * r * r;
        all.push([x, y, r]);
    }
    let base = 120. * 80. - 36. * PI;
    let pct = 100. * removed / base;
    if pct < 20. {
        return Err(format!("only {pct:.2}% removed; need at least 20%"));
    }
    let mut svg = String::from(
        r##"<svg xmlns="http://www.w3.org/2000/svg" viewBox="-8 -8 136 96" width="816" height="576"><rect x="-8" y="-8" width="136" height="96" fill="#0b1726"/><rect width="120" height="80" fill="#b7d0df"/>"##,
    );
    let mut scad = String::from("$fn=128;\ndifference(){\n cube([120,80,6]);\n");
    for (i, [x, y, r]) in all.iter().enumerate() {
        let color = if i < 4 { "#ef932e" } else { "#008379" };
        svg += &format!(
            r##"<circle cx="{x}" cy="{}" r="{r}" fill="#0b1726" stroke="{color}" stroke-width=".55"/>"##,
            80. - y
        );
        scad += &format!(" translate([{x},{y},-1]) cylinder(h=8,r={r});\n");
    }
    Ok(
        serde_json::json!({"svg":svg+"</svg>","scad":scad+"}\n","removed_percent":pct,"mass_g":(base-removed)*6.*0.0027,"holes":p.holes}),
    )
}
#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn rejects_invalid() {
        for (holes, reason) in [
            ("[[1,40,10]]", "edge"),
            ("[[12,12,6]]", "from hole"),
            ("[[40,40,20],[60,40,20]]", "from hole"),
            ("[[60,40,26]]", "radius"),
            ("[[60,40,5]]", "only"),
            ("[]", "expected"),
        ] {
            assert!(build(&format!(r#"{{"holes":{holes}}}"#))
                .unwrap_err()
                .contains(reason));
        }
    }
    #[test]
    fn rejects_extra_fields() {
        assert!(build(r#"{"holes":[[60,40,25]],"width":300}"#).is_err())
    }
    #[test]
    fn verifies_mass_and_exports() {
        let v = build(r#"{"holes":[[60,40,25]]}"#).unwrap();
        assert!((v["mass_g"].as_f64().unwrap() - (9600. - 661. * PI) * 0.0162).abs() < 1e-8);
        assert_eq!(v["scad"].as_str().unwrap().matches("cylinder").count(), 5);
    }
}

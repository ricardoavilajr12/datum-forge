//! Editing preview only. The CUDA CLI gates engineering output.
use eframe::egui::{self, Color32, Pos2, Vec2};
#[derive(Clone, Copy, PartialEq)]
struct Plate {
    offset: f64,
    radius: f64,
}
impl Default for Plate {
    fn default() -> Self {
        Self {
            offset: 25.,
            radius: 20.,
        }
    }
}
impl Plate {
    fn holes(self) -> [[f64; 3]; 2] {
        [
            [60. - self.offset, 40., self.radius],
            [60. + self.offset, 40., self.radius],
        ]
    }
    fn proposal(self) -> String {
        serde_json::json!({"holes":self.holes()}).to_string()
    }
}
impl eframe::App for Plate {
    fn update(&mut self, ctx: &egui::Context, _: &mut eframe::Frame) {
        ctx.set_visuals(egui::Visuals::dark());
        egui::TopBottomPanel::top("title").show(ctx, |ui| {
            ui.add_space(9.);
            ui.horizontal(|ui| {
                ui.heading("DATUM FORGE");
                ui.separator();
                ui.label("Design   /   Mounting plate   /   Draft");
            });
            ui.add_space(9.);
        });
        egui::SidePanel::left("edit")
            .exact_width(265.)
            .show(ctx, |ui| {
                ui.add_space(18.);
                ui.heading("Symmetric cutouts");
                ui.label("120 × 80 × 6 mm   ·   Aluminum");
                ui.separator();
                ui.label("Radius (mm)");
                ui.add(egui::Slider::new(&mut self.radius, 2.0..=25.0));
                ui.label("Offset from center (mm)");
                ui.add(egui::Slider::new(&mut self.offset, 3.0..=42.0));
                if ui.button("Reset dimensions").clicked() {
                    *self = Self::default();
                }
                ui.separator();
                match datum_geometry::build(&self.proposal()) {
                    Ok(v) => {
                        ui.heading(format!("{:.2} g", v["mass_g"].as_f64().unwrap()));
                        ui.label(format!(
                            "{:.2}% lighter",
                            v["removed_percent"].as_f64().unwrap()
                        ));
                        if ui.button("Copy proposal JSON").clicked() {
                            ctx.copy_text(self.proposal());
                        }
                    }
                    Err(e) => {
                        ui.colored_label(Color32::LIGHT_RED, e);
                    }
                }
                ui.separator();
                ui.label("Analytical preview only. CUDA verification pending.");
            });
        egui::CentralPanel::default().show(ctx, |ui| {
            let rect = ui.available_rect_before_wrap();
            let scale = (rect.width() / 140.).min(rect.height() / 100.).max(0.);
            let center = rect.center();
            let p = ui.painter();
            p.rect_filled(
                egui::Rect::from_center_size(center, Vec2::new(120., 80.) * scale),
                4.,
                Color32::from_rgb(181, 205, 222),
            );
            for (i, [x, y, r]) in datum_geometry::MOUNTS
                .into_iter()
                .chain(self.holes())
                .enumerate()
            {
                let point: Pos2 = center + Vec2::new(x as f32 - 60., 40. - y as f32) * scale;
                p.circle_filled(point, r as f32 * scale, Color32::from_rgb(14, 25, 36));
                p.circle_stroke(
                    point,
                    r as f32 * scale,
                    (
                        2.,
                        if i < 4 {
                            Color32::GOLD
                        } else {
                            Color32::LIGHT_BLUE
                        },
                    ),
                );
            }
        });
    }
}
fn main() -> eframe::Result {
    eframe::run_native(
        "Datum Forge",
        eframe::NativeOptions {
            renderer: eframe::Renderer::Wgpu,
            ..Default::default()
        },
        Box::new(|_| Ok(Box::<Plate>::default())),
    )
}
#[test]
fn editing_revalidates() {
    let mut part = Plate::default();
    assert!(datum_geometry::build(&part.proposal()).is_ok());
    part.offset = 10.;
    assert!(datum_geometry::build(&part.proposal()).is_err());
}

use cudarc::{
    driver::{CudaContext, LaunchConfig, PushKernelArg},
    nvrtc::compile_ptx,
};
use std::io::Write;

pub fn render(v: &mut serde_json::Value) -> Result<(), Box<dyn std::error::Error>> {
    let mut circles = super::MOUNTS.to_vec();
    circles.extend(serde_json::from_value::<Vec<[f64; 3]>>(v["holes"].clone())?);
    let count = circles.len() as i32;
    let ctx = CudaContext::new(0)?;
    if ctx.name()? != "NVIDIA RTX A5000" {
        return Err("Datum Forge requires NVIDIA RTX A5000 on device 0".into());
    }
    let stream = ctx.default_stream();
    let module = ctx.load_module(compile_ptx(include_str!("plate.cu"))?)?;
    let kernel = module.load_function("section")?;
    let data = stream.memcpy_stod(circles.as_flattened())?;
    const N: usize = 2400 * 1600;
    let mut pixels = stream.alloc_zeros::<u8>(N)?;
    let mut args = stream.launch_builder(&kernel);
    args.arg(&data).arg(&count).arg(&mut pixels);
    // SAFETY: section reads count triples and writes one byte per bounded thread.
    // Both buffers remain alive through the synchronized readback.
    unsafe { args.launch(LaunchConfig::for_num_elems(N as u32)) }?;
    let image = stream.memcpy_dtov(&pixels)?;
    let mass = image.iter().filter(|&&x| x == 255).count() as f64 / 400.0 * 6.0 * 0.0027;
    if (mass - v["mass_g"].as_f64().unwrap()).abs() > 0.25 {
        return Err("CUDA mass differs by over 0.25 g".into());
    }
    v["cuda_mass_g"] = mass.into();
    let mut out = std::fs::File::create_new("section.pgm")?;
    out.write_all(b"P5\n2400 1600\n255\n")?;
    out.write_all(&image)?;
    Ok(())
}

#[test]
#[ignore = "Requires CUDA 12 NVRTC"]
fn compile_section() {
    compile_ptx(include_str!("plate.cu")).unwrap();
}

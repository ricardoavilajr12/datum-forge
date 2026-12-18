mod gpu;
use datum_geometry::{build, MOUNTS};
use std::io::{self, Read};
fn main() {
    let mut buf = String::new();
    io::stdin().take(65537).read_to_string(&mut buf).unwrap();
    if buf.len() > 65536 {
        std::process::exit(2)
    }
    match build(&buf) {
        Ok(mut v) => {
            if let Err(e) = gpu::render(&mut v) {
                eprintln!("CUDA required: {e}");
                std::process::exit(2)
            }
            println!("{v}")
        }
        Err(e) => {
            eprintln!("{e}");
            std::process::exit(1)
        }
    }
}

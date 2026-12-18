// One thread per 0.05 mm square in the plate cross-section.
// Row zero is the top edge of the exported image.
extern "C" __global__ void section(const double *circles, int count, unsigned char *pixels) {
    int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i >= 2400 * 1600) return;
    double x = (i % 2400 + 0.5) / 20.0;
    double y = 80.0 - (i / 2400 + 0.5) / 20.0;
    for (int j = 0; j < count; ++j) {
        double dx = x - circles[3*j], dy = y - circles[3*j+1];
        double r = circles[3*j+2];
        if (dx*dx + dy*dy <= r*r) {
            pixels[i] = 0;
            return;
        }
    }
    pixels[i] = 255;
}

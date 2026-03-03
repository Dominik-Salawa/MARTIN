int x = 15;

if (x == 15) {
    x = 20;

    if (x == 20) {
        x = 25;

        if (x == 25) {
            x = 100 + 1;

            int old_x = x;
            int y = 101;

            if (old_x == y) {
                x *= 10000;
            }
            if (old_x != y) {
                x = 1;
            }
        }
    }
}
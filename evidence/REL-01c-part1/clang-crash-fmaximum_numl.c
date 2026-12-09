#include <math.h>
#include <stdio.h>
static void show(double v) { printf(" %a", v); }
static void all_l(long double x, long double y) { show(fmaximum_numl(x, y)); }
int main(void) { all_l(1, 2); return 0; }

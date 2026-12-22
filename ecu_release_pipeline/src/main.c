#include "ecu.h"

int main(void)
{
    for (;;) {
        ecu_step();
    }
}

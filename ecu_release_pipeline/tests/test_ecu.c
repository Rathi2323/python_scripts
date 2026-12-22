#include <assert.h>
#include <stdio.h>
#include "ecu.h"
#include "hal.h"

int main(void)
{
#ifdef ECU_BCM
    hal_io.lock_request = true;  ecu_step(); assert(hal_io.doors_locked);
    hal_io.unlock_request = true; ecu_step(); assert(!hal_io.doors_locked);
    hal_io.lock_request = hal_io.unlock_request = false;
    hal_io.speed_kmph = 30; ecu_step();
    assert(hal_io.doors_locked == (MODEL_YEAR >= 2425));
#else
    hal_io.ambient_light = 100; ecu_step();
    assert(hal_io.headlamp_on == (MODEL_YEAR >= 2425));
    hal_io.indicator_switch = true;
    ecu_step(); assert(hal_io.indicator_on);
    ecu_step(); assert(!hal_io.indicator_on);
#endif
    puts("Tests passed");
    return 0;
}

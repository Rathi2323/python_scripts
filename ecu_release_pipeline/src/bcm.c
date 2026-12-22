/* BCM: central door locking */
#include "ecu.h"
#include "hal.h"

#define AUTO_LOCK_SPEED_KMPH 20

void ecu_step(void)
{
    if (hal_io.unlock_request) {
        hal_io.doors_locked = false;
    } else if (hal_io.lock_request) {
        hal_io.doors_locked = true;
    }
#if MODEL_YEAR >= 2425
    /* MY24.25 feature: lock automatically once the car is moving */
    else if (hal_io.speed_kmph >= AUTO_LOCK_SPEED_KMPH) {
        hal_io.doors_locked = true;
    }
#endif
}

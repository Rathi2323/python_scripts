/* ELM: headlamp and turn indicator */
#include "ecu.h"
#include "hal.h"

#define DARK_THRESHOLD 300

void ecu_step(void)
{
    bool on = hal_io.headlamp_switch;
#if MODEL_YEAR >= 2425
    /* MY24.25 feature: automatic headlamp in the dark */
    on = on || (hal_io.ambient_light < DARK_THRESHOLD);
#endif
    hal_io.headlamp_on = on;
    hal_io.indicator_on = hal_io.indicator_switch && !hal_io.indicator_on;
}

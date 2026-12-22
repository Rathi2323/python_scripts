/* Simulated hardware: plain variables stand in for pins and sensors */
#ifndef HAL_H
#define HAL_H
#include <stdbool.h>
#include <stdint.h>
typedef struct {
    bool lock_request, unlock_request, headlamp_switch, indicator_switch;
    uint16_t speed_kmph, ambient_light;
    bool doors_locked, headlamp_on, indicator_on;
} hal_io_t;
extern volatile hal_io_t hal_io;
#endif

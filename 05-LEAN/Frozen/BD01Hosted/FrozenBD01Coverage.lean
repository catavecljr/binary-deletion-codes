import FrozenBD01Word0000
import FrozenBD01Word0256
import FrozenBD01Word0512
import FrozenBD01Word0768
import FrozenBD01Word1024
import FrozenBD01Word1280
import FrozenBD01Word1536
import FrozenBD01Word1792
import FrozenBD01Word2048
import FrozenBD01Word2304
import FrozenBD01Word2560
import FrozenBD01Word2816
import FrozenBD01Word3072
import FrozenBD01Word3328
import FrozenBD01Word3584
import FrozenBD01Word3840
import FrozenBD01Row0000
import FrozenBD01Row0256
import FrozenBD01Row0512
import FrozenBD01Row0768
import FrozenBD01Row1024
import FrozenBD01Row1280
import FrozenBD01Row1536
import FrozenBD01Row1792
import FrozenBD01Row2048
import FrozenBD01Row2304
import FrozenBD01Row2560
import FrozenBD01Row2816
import FrozenBD01Row3072
import FrozenBD01Row3328
import FrozenBD01Order0000
import FrozenBD01Order0256
import FrozenBD01Order0512
import FrozenBD01Order0768
import FrozenBD01Order1024
import FrozenBD01Order1280
import FrozenBD01Order1536
import FrozenBD01Order1792
import FrozenBD01Order2048
import FrozenBD01Order2304
import FrozenBD01Order2560
import FrozenBD01Order2816
import FrozenBD01Order3072
import FrozenBD01Order3328

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem wordInterval0_128 : Span wordPredicate 0 128 :=
  span_append (start := 0) (lenA := 64) (lenB := 64) wordFrom0 wordFrom64

theorem wordInterval128_128 : Span wordPredicate 128 128 :=
  span_append (start := 128) (lenA := 64) (lenB := 64) wordFrom128 wordFrom192

theorem wordInterval256_128 : Span wordPredicate 256 128 :=
  span_append (start := 256) (lenA := 64) (lenB := 64) wordFrom256 wordFrom320

theorem wordInterval384_128 : Span wordPredicate 384 128 :=
  span_append (start := 384) (lenA := 64) (lenB := 64) wordFrom384 wordFrom448

theorem wordInterval512_128 : Span wordPredicate 512 128 :=
  span_append (start := 512) (lenA := 64) (lenB := 64) wordFrom512 wordFrom576

theorem wordInterval640_128 : Span wordPredicate 640 128 :=
  span_append (start := 640) (lenA := 64) (lenB := 64) wordFrom640 wordFrom704

theorem wordInterval768_128 : Span wordPredicate 768 128 :=
  span_append (start := 768) (lenA := 64) (lenB := 64) wordFrom768 wordFrom832

theorem wordInterval896_128 : Span wordPredicate 896 128 :=
  span_append (start := 896) (lenA := 64) (lenB := 64) wordFrom896 wordFrom960

theorem wordInterval1024_128 : Span wordPredicate 1024 128 :=
  span_append (start := 1024) (lenA := 64) (lenB := 64) wordFrom1024 wordFrom1088

theorem wordInterval1152_128 : Span wordPredicate 1152 128 :=
  span_append (start := 1152) (lenA := 64) (lenB := 64) wordFrom1152 wordFrom1216

theorem wordInterval1280_128 : Span wordPredicate 1280 128 :=
  span_append (start := 1280) (lenA := 64) (lenB := 64) wordFrom1280 wordFrom1344

theorem wordInterval1408_128 : Span wordPredicate 1408 128 :=
  span_append (start := 1408) (lenA := 64) (lenB := 64) wordFrom1408 wordFrom1472

theorem wordInterval1536_128 : Span wordPredicate 1536 128 :=
  span_append (start := 1536) (lenA := 64) (lenB := 64) wordFrom1536 wordFrom1600

theorem wordInterval1664_128 : Span wordPredicate 1664 128 :=
  span_append (start := 1664) (lenA := 64) (lenB := 64) wordFrom1664 wordFrom1728

theorem wordInterval1792_128 : Span wordPredicate 1792 128 :=
  span_append (start := 1792) (lenA := 64) (lenB := 64) wordFrom1792 wordFrom1856

theorem wordInterval1920_128 : Span wordPredicate 1920 128 :=
  span_append (start := 1920) (lenA := 64) (lenB := 64) wordFrom1920 wordFrom1984

theorem wordInterval2048_128 : Span wordPredicate 2048 128 :=
  span_append (start := 2048) (lenA := 64) (lenB := 64) wordFrom2048 wordFrom2112

theorem wordInterval2176_128 : Span wordPredicate 2176 128 :=
  span_append (start := 2176) (lenA := 64) (lenB := 64) wordFrom2176 wordFrom2240

theorem wordInterval2304_128 : Span wordPredicate 2304 128 :=
  span_append (start := 2304) (lenA := 64) (lenB := 64) wordFrom2304 wordFrom2368

theorem wordInterval2432_128 : Span wordPredicate 2432 128 :=
  span_append (start := 2432) (lenA := 64) (lenB := 64) wordFrom2432 wordFrom2496

theorem wordInterval2560_128 : Span wordPredicate 2560 128 :=
  span_append (start := 2560) (lenA := 64) (lenB := 64) wordFrom2560 wordFrom2624

theorem wordInterval2688_128 : Span wordPredicate 2688 128 :=
  span_append (start := 2688) (lenA := 64) (lenB := 64) wordFrom2688 wordFrom2752

theorem wordInterval2816_128 : Span wordPredicate 2816 128 :=
  span_append (start := 2816) (lenA := 64) (lenB := 64) wordFrom2816 wordFrom2880

theorem wordInterval2944_128 : Span wordPredicate 2944 128 :=
  span_append (start := 2944) (lenA := 64) (lenB := 64) wordFrom2944 wordFrom3008

theorem wordInterval3072_128 : Span wordPredicate 3072 128 :=
  span_append (start := 3072) (lenA := 64) (lenB := 64) wordFrom3072 wordFrom3136

theorem wordInterval3200_128 : Span wordPredicate 3200 128 :=
  span_append (start := 3200) (lenA := 64) (lenB := 64) wordFrom3200 wordFrom3264

theorem wordInterval3328_128 : Span wordPredicate 3328 128 :=
  span_append (start := 3328) (lenA := 64) (lenB := 64) wordFrom3328 wordFrom3392

theorem wordInterval3456_128 : Span wordPredicate 3456 128 :=
  span_append (start := 3456) (lenA := 64) (lenB := 64) wordFrom3456 wordFrom3520

theorem wordInterval3584_128 : Span wordPredicate 3584 128 :=
  span_append (start := 3584) (lenA := 64) (lenB := 64) wordFrom3584 wordFrom3648

theorem wordInterval3712_128 : Span wordPredicate 3712 128 :=
  span_append (start := 3712) (lenA := 64) (lenB := 64) wordFrom3712 wordFrom3776

theorem wordInterval3840_128 : Span wordPredicate 3840 128 :=
  span_append (start := 3840) (lenA := 64) (lenB := 64) wordFrom3840 wordFrom3904

theorem wordInterval3968_128 : Span wordPredicate 3968 128 :=
  span_append (start := 3968) (lenA := 64) (lenB := 64) wordFrom3968 wordFrom4032

theorem wordInterval0_256 : Span wordPredicate 0 256 :=
  span_append (start := 0) (lenA := 128) (lenB := 128) wordInterval0_128 wordInterval128_128

theorem wordInterval256_256 : Span wordPredicate 256 256 :=
  span_append (start := 256) (lenA := 128) (lenB := 128) wordInterval256_128 wordInterval384_128

theorem wordInterval512_256 : Span wordPredicate 512 256 :=
  span_append (start := 512) (lenA := 128) (lenB := 128) wordInterval512_128 wordInterval640_128

theorem wordInterval768_256 : Span wordPredicate 768 256 :=
  span_append (start := 768) (lenA := 128) (lenB := 128) wordInterval768_128 wordInterval896_128

theorem wordInterval1024_256 : Span wordPredicate 1024 256 :=
  span_append (start := 1024) (lenA := 128) (lenB := 128) wordInterval1024_128 wordInterval1152_128

theorem wordInterval1280_256 : Span wordPredicate 1280 256 :=
  span_append (start := 1280) (lenA := 128) (lenB := 128) wordInterval1280_128 wordInterval1408_128

theorem wordInterval1536_256 : Span wordPredicate 1536 256 :=
  span_append (start := 1536) (lenA := 128) (lenB := 128) wordInterval1536_128 wordInterval1664_128

theorem wordInterval1792_256 : Span wordPredicate 1792 256 :=
  span_append (start := 1792) (lenA := 128) (lenB := 128) wordInterval1792_128 wordInterval1920_128

theorem wordInterval2048_256 : Span wordPredicate 2048 256 :=
  span_append (start := 2048) (lenA := 128) (lenB := 128) wordInterval2048_128 wordInterval2176_128

theorem wordInterval2304_256 : Span wordPredicate 2304 256 :=
  span_append (start := 2304) (lenA := 128) (lenB := 128) wordInterval2304_128 wordInterval2432_128

theorem wordInterval2560_256 : Span wordPredicate 2560 256 :=
  span_append (start := 2560) (lenA := 128) (lenB := 128) wordInterval2560_128 wordInterval2688_128

theorem wordInterval2816_256 : Span wordPredicate 2816 256 :=
  span_append (start := 2816) (lenA := 128) (lenB := 128) wordInterval2816_128 wordInterval2944_128

theorem wordInterval3072_256 : Span wordPredicate 3072 256 :=
  span_append (start := 3072) (lenA := 128) (lenB := 128) wordInterval3072_128 wordInterval3200_128

theorem wordInterval3328_256 : Span wordPredicate 3328 256 :=
  span_append (start := 3328) (lenA := 128) (lenB := 128) wordInterval3328_128 wordInterval3456_128

theorem wordInterval3584_256 : Span wordPredicate 3584 256 :=
  span_append (start := 3584) (lenA := 128) (lenB := 128) wordInterval3584_128 wordInterval3712_128

theorem wordInterval3840_256 : Span wordPredicate 3840 256 :=
  span_append (start := 3840) (lenA := 128) (lenB := 128) wordInterval3840_128 wordInterval3968_128

theorem wordInterval0_512 : Span wordPredicate 0 512 :=
  span_append (start := 0) (lenA := 256) (lenB := 256) wordInterval0_256 wordInterval256_256

theorem wordInterval512_512 : Span wordPredicate 512 512 :=
  span_append (start := 512) (lenA := 256) (lenB := 256) wordInterval512_256 wordInterval768_256

theorem wordInterval1024_512 : Span wordPredicate 1024 512 :=
  span_append (start := 1024) (lenA := 256) (lenB := 256) wordInterval1024_256 wordInterval1280_256

theorem wordInterval1536_512 : Span wordPredicate 1536 512 :=
  span_append (start := 1536) (lenA := 256) (lenB := 256) wordInterval1536_256 wordInterval1792_256

theorem wordInterval2048_512 : Span wordPredicate 2048 512 :=
  span_append (start := 2048) (lenA := 256) (lenB := 256) wordInterval2048_256 wordInterval2304_256

theorem wordInterval2560_512 : Span wordPredicate 2560 512 :=
  span_append (start := 2560) (lenA := 256) (lenB := 256) wordInterval2560_256 wordInterval2816_256

theorem wordInterval3072_512 : Span wordPredicate 3072 512 :=
  span_append (start := 3072) (lenA := 256) (lenB := 256) wordInterval3072_256 wordInterval3328_256

theorem wordInterval3584_512 : Span wordPredicate 3584 512 :=
  span_append (start := 3584) (lenA := 256) (lenB := 256) wordInterval3584_256 wordInterval3840_256

theorem wordInterval0_1024 : Span wordPredicate 0 1024 :=
  span_append (start := 0) (lenA := 512) (lenB := 512) wordInterval0_512 wordInterval512_512

theorem wordInterval1024_1024 : Span wordPredicate 1024 1024 :=
  span_append (start := 1024) (lenA := 512) (lenB := 512) wordInterval1024_512 wordInterval1536_512

theorem wordInterval2048_1024 : Span wordPredicate 2048 1024 :=
  span_append (start := 2048) (lenA := 512) (lenB := 512) wordInterval2048_512 wordInterval2560_512

theorem wordInterval3072_1024 : Span wordPredicate 3072 1024 :=
  span_append (start := 3072) (lenA := 512) (lenB := 512) wordInterval3072_512 wordInterval3584_512

theorem wordInterval0_2048 : Span wordPredicate 0 2048 :=
  span_append (start := 0) (lenA := 1024) (lenB := 1024) wordInterval0_1024 wordInterval1024_1024

theorem wordInterval2048_2048 : Span wordPredicate 2048 2048 :=
  span_append (start := 2048) (lenA := 1024) (lenB := 1024) wordInterval2048_1024 wordInterval3072_1024

theorem wordInterval0_4096 : Span wordPredicate 0 4096 :=
  span_append (start := 0) (lenA := 2048) (lenB := 2048) wordInterval0_2048 wordInterval2048_2048

theorem wordSpan : Span wordPredicate 0 4096 := wordInterval0_4096

theorem rowInterval0_128 : Span rowPredicate 0 128 :=
  span_append (start := 0) (lenA := 64) (lenB := 64) rowFrom0 rowFrom64

theorem rowInterval128_128 : Span rowPredicate 128 128 :=
  span_append (start := 128) (lenA := 64) (lenB := 64) rowFrom128 rowFrom192

theorem rowInterval256_128 : Span rowPredicate 256 128 :=
  span_append (start := 256) (lenA := 64) (lenB := 64) rowFrom256 rowFrom320

theorem rowInterval384_128 : Span rowPredicate 384 128 :=
  span_append (start := 384) (lenA := 64) (lenB := 64) rowFrom384 rowFrom448

theorem rowInterval512_128 : Span rowPredicate 512 128 :=
  span_append (start := 512) (lenA := 64) (lenB := 64) rowFrom512 rowFrom576

theorem rowInterval640_128 : Span rowPredicate 640 128 :=
  span_append (start := 640) (lenA := 64) (lenB := 64) rowFrom640 rowFrom704

theorem rowInterval768_128 : Span rowPredicate 768 128 :=
  span_append (start := 768) (lenA := 64) (lenB := 64) rowFrom768 rowFrom832

theorem rowInterval896_128 : Span rowPredicate 896 128 :=
  span_append (start := 896) (lenA := 64) (lenB := 64) rowFrom896 rowFrom960

theorem rowInterval1024_128 : Span rowPredicate 1024 128 :=
  span_append (start := 1024) (lenA := 64) (lenB := 64) rowFrom1024 rowFrom1088

theorem rowInterval1152_128 : Span rowPredicate 1152 128 :=
  span_append (start := 1152) (lenA := 64) (lenB := 64) rowFrom1152 rowFrom1216

theorem rowInterval1280_128 : Span rowPredicate 1280 128 :=
  span_append (start := 1280) (lenA := 64) (lenB := 64) rowFrom1280 rowFrom1344

theorem rowInterval1408_128 : Span rowPredicate 1408 128 :=
  span_append (start := 1408) (lenA := 64) (lenB := 64) rowFrom1408 rowFrom1472

theorem rowInterval1536_128 : Span rowPredicate 1536 128 :=
  span_append (start := 1536) (lenA := 64) (lenB := 64) rowFrom1536 rowFrom1600

theorem rowInterval1664_128 : Span rowPredicate 1664 128 :=
  span_append (start := 1664) (lenA := 64) (lenB := 64) rowFrom1664 rowFrom1728

theorem rowInterval1792_128 : Span rowPredicate 1792 128 :=
  span_append (start := 1792) (lenA := 64) (lenB := 64) rowFrom1792 rowFrom1856

theorem rowInterval1920_128 : Span rowPredicate 1920 128 :=
  span_append (start := 1920) (lenA := 64) (lenB := 64) rowFrom1920 rowFrom1984

theorem rowInterval2048_128 : Span rowPredicate 2048 128 :=
  span_append (start := 2048) (lenA := 64) (lenB := 64) rowFrom2048 rowFrom2112

theorem rowInterval2176_128 : Span rowPredicate 2176 128 :=
  span_append (start := 2176) (lenA := 64) (lenB := 64) rowFrom2176 rowFrom2240

theorem rowInterval2304_128 : Span rowPredicate 2304 128 :=
  span_append (start := 2304) (lenA := 64) (lenB := 64) rowFrom2304 rowFrom2368

theorem rowInterval2432_128 : Span rowPredicate 2432 128 :=
  span_append (start := 2432) (lenA := 64) (lenB := 64) rowFrom2432 rowFrom2496

theorem rowInterval2560_128 : Span rowPredicate 2560 128 :=
  span_append (start := 2560) (lenA := 64) (lenB := 64) rowFrom2560 rowFrom2624

theorem rowInterval2688_128 : Span rowPredicate 2688 128 :=
  span_append (start := 2688) (lenA := 64) (lenB := 64) rowFrom2688 rowFrom2752

theorem rowInterval2816_128 : Span rowPredicate 2816 128 :=
  span_append (start := 2816) (lenA := 64) (lenB := 64) rowFrom2816 rowFrom2880

theorem rowInterval2944_128 : Span rowPredicate 2944 128 :=
  span_append (start := 2944) (lenA := 64) (lenB := 64) rowFrom2944 rowFrom3008

theorem rowInterval3072_128 : Span rowPredicate 3072 128 :=
  span_append (start := 3072) (lenA := 64) (lenB := 64) rowFrom3072 rowFrom3136

theorem rowInterval3200_128 : Span rowPredicate 3200 128 :=
  span_append (start := 3200) (lenA := 64) (lenB := 64) rowFrom3200 rowFrom3264

theorem rowInterval3328_128 : Span rowPredicate 3328 128 :=
  span_append (start := 3328) (lenA := 64) (lenB := 64) rowFrom3328 rowFrom3392

theorem rowInterval0_256 : Span rowPredicate 0 256 :=
  span_append (start := 0) (lenA := 128) (lenB := 128) rowInterval0_128 rowInterval128_128

theorem rowInterval256_256 : Span rowPredicate 256 256 :=
  span_append (start := 256) (lenA := 128) (lenB := 128) rowInterval256_128 rowInterval384_128

theorem rowInterval512_256 : Span rowPredicate 512 256 :=
  span_append (start := 512) (lenA := 128) (lenB := 128) rowInterval512_128 rowInterval640_128

theorem rowInterval768_256 : Span rowPredicate 768 256 :=
  span_append (start := 768) (lenA := 128) (lenB := 128) rowInterval768_128 rowInterval896_128

theorem rowInterval1024_256 : Span rowPredicate 1024 256 :=
  span_append (start := 1024) (lenA := 128) (lenB := 128) rowInterval1024_128 rowInterval1152_128

theorem rowInterval1280_256 : Span rowPredicate 1280 256 :=
  span_append (start := 1280) (lenA := 128) (lenB := 128) rowInterval1280_128 rowInterval1408_128

theorem rowInterval1536_256 : Span rowPredicate 1536 256 :=
  span_append (start := 1536) (lenA := 128) (lenB := 128) rowInterval1536_128 rowInterval1664_128

theorem rowInterval1792_256 : Span rowPredicate 1792 256 :=
  span_append (start := 1792) (lenA := 128) (lenB := 128) rowInterval1792_128 rowInterval1920_128

theorem rowInterval2048_256 : Span rowPredicate 2048 256 :=
  span_append (start := 2048) (lenA := 128) (lenB := 128) rowInterval2048_128 rowInterval2176_128

theorem rowInterval2304_256 : Span rowPredicate 2304 256 :=
  span_append (start := 2304) (lenA := 128) (lenB := 128) rowInterval2304_128 rowInterval2432_128

theorem rowInterval2560_256 : Span rowPredicate 2560 256 :=
  span_append (start := 2560) (lenA := 128) (lenB := 128) rowInterval2560_128 rowInterval2688_128

theorem rowInterval2816_256 : Span rowPredicate 2816 256 :=
  span_append (start := 2816) (lenA := 128) (lenB := 128) rowInterval2816_128 rowInterval2944_128

theorem rowInterval3072_256 : Span rowPredicate 3072 256 :=
  span_append (start := 3072) (lenA := 128) (lenB := 128) rowInterval3072_128 rowInterval3200_128

theorem rowInterval3328_170 : Span rowPredicate 3328 170 :=
  span_append (start := 3328) (lenA := 128) (lenB := 42) rowInterval3328_128 rowFrom3456

theorem rowInterval0_512 : Span rowPredicate 0 512 :=
  span_append (start := 0) (lenA := 256) (lenB := 256) rowInterval0_256 rowInterval256_256

theorem rowInterval512_512 : Span rowPredicate 512 512 :=
  span_append (start := 512) (lenA := 256) (lenB := 256) rowInterval512_256 rowInterval768_256

theorem rowInterval1024_512 : Span rowPredicate 1024 512 :=
  span_append (start := 1024) (lenA := 256) (lenB := 256) rowInterval1024_256 rowInterval1280_256

theorem rowInterval1536_512 : Span rowPredicate 1536 512 :=
  span_append (start := 1536) (lenA := 256) (lenB := 256) rowInterval1536_256 rowInterval1792_256

theorem rowInterval2048_512 : Span rowPredicate 2048 512 :=
  span_append (start := 2048) (lenA := 256) (lenB := 256) rowInterval2048_256 rowInterval2304_256

theorem rowInterval2560_512 : Span rowPredicate 2560 512 :=
  span_append (start := 2560) (lenA := 256) (lenB := 256) rowInterval2560_256 rowInterval2816_256

theorem rowInterval3072_426 : Span rowPredicate 3072 426 :=
  span_append (start := 3072) (lenA := 256) (lenB := 170) rowInterval3072_256 rowInterval3328_170

theorem rowInterval0_1024 : Span rowPredicate 0 1024 :=
  span_append (start := 0) (lenA := 512) (lenB := 512) rowInterval0_512 rowInterval512_512

theorem rowInterval1024_1024 : Span rowPredicate 1024 1024 :=
  span_append (start := 1024) (lenA := 512) (lenB := 512) rowInterval1024_512 rowInterval1536_512

theorem rowInterval2048_1024 : Span rowPredicate 2048 1024 :=
  span_append (start := 2048) (lenA := 512) (lenB := 512) rowInterval2048_512 rowInterval2560_512

theorem rowInterval0_2048 : Span rowPredicate 0 2048 :=
  span_append (start := 0) (lenA := 1024) (lenB := 1024) rowInterval0_1024 rowInterval1024_1024

theorem rowInterval2048_1450 : Span rowPredicate 2048 1450 :=
  span_append (start := 2048) (lenA := 1024) (lenB := 426) rowInterval2048_1024 rowInterval3072_426

theorem rowInterval0_3498 : Span rowPredicate 0 3498 :=
  span_append (start := 0) (lenA := 2048) (lenB := 1450) rowInterval0_2048 rowInterval2048_1450

theorem rowSpan : Span rowPredicate 0 3498 := rowInterval0_3498

theorem orderInterval0_128 : Span orderPredicate 0 128 :=
  span_append (start := 0) (lenA := 64) (lenB := 64) orderFrom0 orderFrom64

theorem orderInterval128_128 : Span orderPredicate 128 128 :=
  span_append (start := 128) (lenA := 64) (lenB := 64) orderFrom128 orderFrom192

theorem orderInterval256_128 : Span orderPredicate 256 128 :=
  span_append (start := 256) (lenA := 64) (lenB := 64) orderFrom256 orderFrom320

theorem orderInterval384_128 : Span orderPredicate 384 128 :=
  span_append (start := 384) (lenA := 64) (lenB := 64) orderFrom384 orderFrom448

theorem orderInterval512_128 : Span orderPredicate 512 128 :=
  span_append (start := 512) (lenA := 64) (lenB := 64) orderFrom512 orderFrom576

theorem orderInterval640_128 : Span orderPredicate 640 128 :=
  span_append (start := 640) (lenA := 64) (lenB := 64) orderFrom640 orderFrom704

theorem orderInterval768_128 : Span orderPredicate 768 128 :=
  span_append (start := 768) (lenA := 64) (lenB := 64) orderFrom768 orderFrom832

theorem orderInterval896_128 : Span orderPredicate 896 128 :=
  span_append (start := 896) (lenA := 64) (lenB := 64) orderFrom896 orderFrom960

theorem orderInterval1024_128 : Span orderPredicate 1024 128 :=
  span_append (start := 1024) (lenA := 64) (lenB := 64) orderFrom1024 orderFrom1088

theorem orderInterval1152_128 : Span orderPredicate 1152 128 :=
  span_append (start := 1152) (lenA := 64) (lenB := 64) orderFrom1152 orderFrom1216

theorem orderInterval1280_128 : Span orderPredicate 1280 128 :=
  span_append (start := 1280) (lenA := 64) (lenB := 64) orderFrom1280 orderFrom1344

theorem orderInterval1408_128 : Span orderPredicate 1408 128 :=
  span_append (start := 1408) (lenA := 64) (lenB := 64) orderFrom1408 orderFrom1472

theorem orderInterval1536_128 : Span orderPredicate 1536 128 :=
  span_append (start := 1536) (lenA := 64) (lenB := 64) orderFrom1536 orderFrom1600

theorem orderInterval1664_128 : Span orderPredicate 1664 128 :=
  span_append (start := 1664) (lenA := 64) (lenB := 64) orderFrom1664 orderFrom1728

theorem orderInterval1792_128 : Span orderPredicate 1792 128 :=
  span_append (start := 1792) (lenA := 64) (lenB := 64) orderFrom1792 orderFrom1856

theorem orderInterval1920_128 : Span orderPredicate 1920 128 :=
  span_append (start := 1920) (lenA := 64) (lenB := 64) orderFrom1920 orderFrom1984

theorem orderInterval2048_128 : Span orderPredicate 2048 128 :=
  span_append (start := 2048) (lenA := 64) (lenB := 64) orderFrom2048 orderFrom2112

theorem orderInterval2176_128 : Span orderPredicate 2176 128 :=
  span_append (start := 2176) (lenA := 64) (lenB := 64) orderFrom2176 orderFrom2240

theorem orderInterval2304_128 : Span orderPredicate 2304 128 :=
  span_append (start := 2304) (lenA := 64) (lenB := 64) orderFrom2304 orderFrom2368

theorem orderInterval2432_128 : Span orderPredicate 2432 128 :=
  span_append (start := 2432) (lenA := 64) (lenB := 64) orderFrom2432 orderFrom2496

theorem orderInterval2560_128 : Span orderPredicate 2560 128 :=
  span_append (start := 2560) (lenA := 64) (lenB := 64) orderFrom2560 orderFrom2624

theorem orderInterval2688_128 : Span orderPredicate 2688 128 :=
  span_append (start := 2688) (lenA := 64) (lenB := 64) orderFrom2688 orderFrom2752

theorem orderInterval2816_128 : Span orderPredicate 2816 128 :=
  span_append (start := 2816) (lenA := 64) (lenB := 64) orderFrom2816 orderFrom2880

theorem orderInterval2944_128 : Span orderPredicate 2944 128 :=
  span_append (start := 2944) (lenA := 64) (lenB := 64) orderFrom2944 orderFrom3008

theorem orderInterval3072_128 : Span orderPredicate 3072 128 :=
  span_append (start := 3072) (lenA := 64) (lenB := 64) orderFrom3072 orderFrom3136

theorem orderInterval3200_128 : Span orderPredicate 3200 128 :=
  span_append (start := 3200) (lenA := 64) (lenB := 64) orderFrom3200 orderFrom3264

theorem orderInterval3328_128 : Span orderPredicate 3328 128 :=
  span_append (start := 3328) (lenA := 64) (lenB := 64) orderFrom3328 orderFrom3392

theorem orderInterval0_256 : Span orderPredicate 0 256 :=
  span_append (start := 0) (lenA := 128) (lenB := 128) orderInterval0_128 orderInterval128_128

theorem orderInterval256_256 : Span orderPredicate 256 256 :=
  span_append (start := 256) (lenA := 128) (lenB := 128) orderInterval256_128 orderInterval384_128

theorem orderInterval512_256 : Span orderPredicate 512 256 :=
  span_append (start := 512) (lenA := 128) (lenB := 128) orderInterval512_128 orderInterval640_128

theorem orderInterval768_256 : Span orderPredicate 768 256 :=
  span_append (start := 768) (lenA := 128) (lenB := 128) orderInterval768_128 orderInterval896_128

theorem orderInterval1024_256 : Span orderPredicate 1024 256 :=
  span_append (start := 1024) (lenA := 128) (lenB := 128) orderInterval1024_128 orderInterval1152_128

theorem orderInterval1280_256 : Span orderPredicate 1280 256 :=
  span_append (start := 1280) (lenA := 128) (lenB := 128) orderInterval1280_128 orderInterval1408_128

theorem orderInterval1536_256 : Span orderPredicate 1536 256 :=
  span_append (start := 1536) (lenA := 128) (lenB := 128) orderInterval1536_128 orderInterval1664_128

theorem orderInterval1792_256 : Span orderPredicate 1792 256 :=
  span_append (start := 1792) (lenA := 128) (lenB := 128) orderInterval1792_128 orderInterval1920_128

theorem orderInterval2048_256 : Span orderPredicate 2048 256 :=
  span_append (start := 2048) (lenA := 128) (lenB := 128) orderInterval2048_128 orderInterval2176_128

theorem orderInterval2304_256 : Span orderPredicate 2304 256 :=
  span_append (start := 2304) (lenA := 128) (lenB := 128) orderInterval2304_128 orderInterval2432_128

theorem orderInterval2560_256 : Span orderPredicate 2560 256 :=
  span_append (start := 2560) (lenA := 128) (lenB := 128) orderInterval2560_128 orderInterval2688_128

theorem orderInterval2816_256 : Span orderPredicate 2816 256 :=
  span_append (start := 2816) (lenA := 128) (lenB := 128) orderInterval2816_128 orderInterval2944_128

theorem orderInterval3072_256 : Span orderPredicate 3072 256 :=
  span_append (start := 3072) (lenA := 128) (lenB := 128) orderInterval3072_128 orderInterval3200_128

theorem orderInterval3328_169 : Span orderPredicate 3328 169 :=
  span_append (start := 3328) (lenA := 128) (lenB := 41) orderInterval3328_128 orderFrom3456

theorem orderInterval0_512 : Span orderPredicate 0 512 :=
  span_append (start := 0) (lenA := 256) (lenB := 256) orderInterval0_256 orderInterval256_256

theorem orderInterval512_512 : Span orderPredicate 512 512 :=
  span_append (start := 512) (lenA := 256) (lenB := 256) orderInterval512_256 orderInterval768_256

theorem orderInterval1024_512 : Span orderPredicate 1024 512 :=
  span_append (start := 1024) (lenA := 256) (lenB := 256) orderInterval1024_256 orderInterval1280_256

theorem orderInterval1536_512 : Span orderPredicate 1536 512 :=
  span_append (start := 1536) (lenA := 256) (lenB := 256) orderInterval1536_256 orderInterval1792_256

theorem orderInterval2048_512 : Span orderPredicate 2048 512 :=
  span_append (start := 2048) (lenA := 256) (lenB := 256) orderInterval2048_256 orderInterval2304_256

theorem orderInterval2560_512 : Span orderPredicate 2560 512 :=
  span_append (start := 2560) (lenA := 256) (lenB := 256) orderInterval2560_256 orderInterval2816_256

theorem orderInterval3072_425 : Span orderPredicate 3072 425 :=
  span_append (start := 3072) (lenA := 256) (lenB := 169) orderInterval3072_256 orderInterval3328_169

theorem orderInterval0_1024 : Span orderPredicate 0 1024 :=
  span_append (start := 0) (lenA := 512) (lenB := 512) orderInterval0_512 orderInterval512_512

theorem orderInterval1024_1024 : Span orderPredicate 1024 1024 :=
  span_append (start := 1024) (lenA := 512) (lenB := 512) orderInterval1024_512 orderInterval1536_512

theorem orderInterval2048_1024 : Span orderPredicate 2048 1024 :=
  span_append (start := 2048) (lenA := 512) (lenB := 512) orderInterval2048_512 orderInterval2560_512

theorem orderInterval0_2048 : Span orderPredicate 0 2048 :=
  span_append (start := 0) (lenA := 1024) (lenB := 1024) orderInterval0_1024 orderInterval1024_1024

theorem orderInterval2048_1449 : Span orderPredicate 2048 1449 :=
  span_append (start := 2048) (lenA := 1024) (lenB := 425) orderInterval2048_1024 orderInterval3072_425

theorem orderInterval0_3497 : Span orderPredicate 0 3497 :=
  span_append (start := 0) (lenA := 2048) (lenB := 1449) orderInterval0_2048 orderInterval2048_1449

theorem frozenOrderSteps : Span orderPredicate 0 3497 := orderInterval0_3497

theorem frozen_membership (b : Nat) :
    b ∈ boundRows ↔ (∃ w : Word 12, wordBallMask 12 3 w = b) ∧ retainedMask 12 3 b = true :=
  membership (n := 12) (t := 3) boundRows_index wordSpan rowSpan b

#check frozen_membership
#print axioms frozen_membership

end BinaryDeletion.Frozen.BD01

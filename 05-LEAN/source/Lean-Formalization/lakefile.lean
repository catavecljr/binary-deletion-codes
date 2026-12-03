
import Lake
open Lake DSL

package binaryDeletionFormalization where
  version := v!"0.1.0"

require mathlib from ".lake/packages/mathlib"

@[default_target]
lean_lib BinaryDeletionFormalization

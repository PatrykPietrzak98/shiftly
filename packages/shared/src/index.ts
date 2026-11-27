import { z } from "zod";

// Przykładowy wspólny schemat: używaj go w web, mobile i przy komunikacji z solverem.
export const Shift = z.object({
  employeeId: z.string(),
  start: z.coerce.date(),
  end: z.coerce.date(),
});

export type Shift = z.infer<typeof Shift>;

const COLOR_MAP: Record<string, number> = {
  black: 0,
  brown: 1,
  red: 2,
  orange: 3,
  yellow: 4,
  green: 5,
  blue: 6,
  violet: 7,
  grey: 8,
  white: 9,
};

export function decodedValue(colors: string[]): number {
  const firstDigit = COLOR_MAP[colors[0]];
  const secondDigit = COLOR_MAP[colors[1]];
  
  return firstDigit * 10 + secondDigit;
}
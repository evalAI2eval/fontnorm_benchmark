const fontArray = [
  { fontName: "Lemonada", fontType: "sans-serif", arabic: true },
  { fontName: "Lateef", fontType: "sans-serif", arabic: true },
  { fontName: "Poppins", fontType: "sans-serif", arabic: false },
  { fontName: "Noto Serif", fontType: "serif", arabic: false },
  { fontName: "Georgia", fontType: "serif", arabic: false },
  { fontName: "Merriweather", fontType: "serif", arabic: false },
  { fontName: "Amiri", fontType: "serif", arabic: true },
  { fontName: "Noto Naskh Arabic", fontType: "serif", arabic: true },
];
const baseSize = "16px";
function weightedNormalization(groupName, targetFont, controlFont, pixelSize) {
  let xHeightWeight =
    (fontAttributes[controlFont].xHeight / fontAttributes[targetFont].xHeight) *
    relativeImportance[groupName].xHeight;
  let characterHeightWeight =
    (fontAttributes[controlFont].avgHeight /
      fontAttributes[targetFont].avgHeight) *
    relativeImportance[groupName].characterHeight;

  let ascenderWeight =
    (fontAttributes[controlFont].avgAscender /
      fontAttributes[targetFont].avgAscender) *
    relativeImportance[groupName].ascender;
  console.log(
    `fontAttributes[controlFont].avgAscender: ${fontAttributes[controlFont].avgAscender}, fontAttributes[targetFont].avgAscender: ${fontAttributes[targetFont].avgAscender}, relativeImportance[groupName].ascender: ${relativeImportance[groupName].ascender}`,
  );
  let descenderWeight =
    (fontAttributes[controlFont].avgDescender /
      fontAttributes[targetFont].avgDescender) *
    relativeImportance[groupName].descender;
  let characterWidthWeight =
    (fontAttributes[controlFont].avgWidth /
      fontAttributes[targetFont].avgWidth) *
    relativeImportance[groupName].characterWidth;
  let weightWeight =
    (fontAttributes[controlFont].avgWeight /
      fontAttributes[targetFont].avgWeight) *
    relativeImportance[groupName].weight;
  let characterSpacingWeight =
    (fontAttributes[controlFont].avgSpacing /
      fontAttributes[targetFont].avgSpacing) *
    relativeImportance[groupName].characterSpacing;
  console.log(
    `xHeightWeight: ${xHeightWeight}, characterHeightWeight: ${characterHeightWeight}, ascenderWeight: ${ascenderWeight}, descenderWeight: ${descenderWeight}, characterWidthWeight: ${characterWidthWeight}, weightWeight: ${weightWeight}, characterSpacingWeight: ${characterSpacingWeight}`,
  );
  let weightedSum =
    xHeightWeight +
    characterHeightWeight +
    ascenderWeight +
    descenderWeight +
    characterWidthWeight +
    weightWeight +
    characterSpacingWeight;

  let pixelSizeNumber = parseFloat(pixelSize);
  let newTargetSizePx = pixelSizeNumber * weightedSum;
  newTargetSizePx = newTargetSizePx + "px";
  return newTargetSizePx;
}

function normalizeFonts(sourceDimensionCm, targetDimensionCm, pixelSize) {
  console.log(
    `in normalizeFonts\n sourceDimensionCm: ${sourceDimensionCm}, targetDimensionCm: ${targetDimensionCm}, pixelSize: ${pixelSize}`,
  );
  pixelSizeNumber = parseFloat(pixelSize);
  newSourceDimensionPx =
    (targetDimensionCm * pixelSizeNumber) / sourceDimensionCm;
  newSourceDimensionPx = newSourceDimensionPx + "px";
  return newSourceDimensionPx;
}

function renderAllFonts() {
  // const targetDiv = document.getElementById("target");
  // renderRow(fontArray, baseSize, targetDiv);
  normalizedDescenderPx = normalizeFonts(
    fontAttributes[fontArray[0]].avgDescender,
    fontAttributes[fontArray[1]].avgDescender,
    baseSize,
  );
  weightedNormalizedPxLongDescender = weightedNormalization(
    "LongDescender",
    fontArray[0].fontName,
    fontArray[1].fontName,
    baseSize,
  );
  console.log(`normalizedDescenderPx: ${normalizedDescenderPx}`);
  console.log(
    `weightedNormalizedPxLongDescender: ${weightedNormalizedPxLongDescender}`,
  );
  // Render normalized size
  // renderRow(normalizedFontArray, normalizedDescenderPx, targetDiv);
  // renderRow(
  //   normalizedFontArray,
  //   weightedNormalizedPxLongDescender,
  //   targetDiv,
  // );
}

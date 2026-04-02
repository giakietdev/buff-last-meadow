const interval = setInterval(() => {
  const allElements = document.querySelectorAll('button, div[class*="button"], div[class*="btn"], [role="button"]');
  
  for (const el of allElements) {
    if (el.innerText && el.innerText.includes('Phiêu')) {
      el.click();
      break;
    }
  }
}, 1);
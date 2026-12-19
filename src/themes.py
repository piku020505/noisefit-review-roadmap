"""Theme dictionary for smartwatch companion-app reviews. Patterns are matched on lower-cased text.
Built by reading samples of NoiseFit 1-2 star reviews, then checked by hand on a random sample
(see outputs/theme_check.csv)."""
THEMES = {
    "Pairing & connection": r"\b(?:(?<!support )(?<!care )connect\w*|disconnect\w*|pair\w*|bluetooth|bt\b|qr code|scan\w*|not detect\w*|can.?t find (?:the )?(?:watch|device))",
    "Data not syncing": r"\b(?:sync\w*|not (?:showing|updat\w*|record\w*|reflect\w*)|no data|data (?:is )?(?:not|missing|lost)|history|historical|doesn.?t update|data (?:is )?gone|data \w+ missing)",
    "Login & account errors": r"\b(?:log ?in|log ?out|logs? me out|sign ?in|otp|token|account|password|verification|register\w*)",
    "Broke after an update": r"\b(?:after (?:\w+ ){0,3}updat\w*|since (?:\w+ ){0,2}update|new version|latest version|updated (?:the )?app)",
    "Notifications": r"\b(?:notification\w*|notify|whatsapp msg|call alert|alerts?)\b",
    "Watch faces & paywall": r"\b(?:watch ?faces?|dial\w*|wallpaper|gold|premium|subscri\w*|membership|pay(?:ing)? for|paid|unlock\w*|charg(?:e|es|ing) (?:money )?for|asking (?:for )?money|additional payment|pay extra)",
    "Health metrics (sleep, HR, steps)": r"\b(?:accura\w*|inaccura\w*|heart ?rate|\bhr\b|spo2|oxygen|sleep|step ?count\w*|steps? (?:are|is|not|count\w*)|calorie\w*|stress)",
    "Slow, crashes, blank screens": r"\b(?:crash\w*|hang\w*|slow|lag\w*|freez\w*|stuck|loading|blank (?:screen|page)|not open\w*|keeps? stopping|white screen|throws? me|closes? (?:itself|automatically|instantly))",
    "Customer support": r"\b(?:customer (?:care|service|support)|support team|no response|complain\w*|helpline|service cent\w*|call cent\w*|call(?:ed)? (?:the )?(?:number|support))",
    "Phone battery drain": r"\b(?:drain\w*|battery (?:of my )?(?:phone|mobile)|phone battery|mobile battery|consumes? (?:\w+ ){0,3}battery)",
    "Watch hardware faults": r"\b(?:stopped working|(?:watch|it) is (?:completely )?dead|switch\w* off|charging|charger|strap|battery (?:life|backup)|display (?:is )?(?:not|broken|lines))",
}

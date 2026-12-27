Mitt ansvarsområde är inomhustemperatur. Jag har använt mig av Python och FastAPI för att skapa ett REST API som tar emot temperaturmätningar från ClimateRelay. Mätningarna tas emot av min endpoint och skickas sedan vidare till min service där de valideras genom if-satser. Om mätningen är giltig sparas den i en lista i mitt repository och kan sedan hämtas genom ett GET-anrop. Om mätningen är ogiltig returneras ett felmeddelande och mätningen sparas inte i listan. Mätningarna försvinner när applikationen startas om.

För att kunna köra applikationen behöver man ha Python installerat samt biblioteken FastAPI och Uvicorn. Applikationen startas genom Uvicorn och körs på localhost med port 8000.

Min POST-endpoint tar emot temperaturmätningar från ClimateRelay genom följande adress:

http://localhost:8000/api/measurements/inside/temperature

Min GET-endpoint hämtar den senaste giltiga temperaturmätningen genom följande adress:

http://localhost:8000/api/measurements/inside/temperature/latest

Jag har använt mig av pytest för att skapa två automatiserade tester. Det första testet kontrollerar att en giltig temperaturmätning accepteras, sparas och kan hämtas. Mitt andra test kontrollerar att en negativ temperatur avvisas, att rätt felmeddelande returneras och att mätningen inte sparas i listan. Båda testerna blev godkända och mer information om testerna och deras resultat finns i testfallbeskrivning.md.

AI har använts i denna uppgift för att hjälpa mig kontrollera koden att den är korrekt, AI har hjälpt mig att förstå hur och varför jag skriver vissa komandos i powershell och vad vissa biblotek i python gör.

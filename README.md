# Translation
## Service included
* Translation : Translate text from **Arabic** to **English** ​​and vice versa.
>## Usage
#### Analysis  
Default Port: 5001  
status-code: 200  
### Translation time
> POST `http://localhost:{port}/{translation}`
```jsonc
{
    "id": "test_id", //id for the request
    "texts": , // any text to be sent to the server
    "scr_lang": "en", // en or ar 
    "trg_lang": "ar", // ar or
}
```
> **Response**
```jsonc
{
    "id": "test_id",
    "translation": "translated text"
}
```
> **Status codes**  
* **200** : succeful status  
* **400**
  - Text should be a string, got {type(text)}  .
  - Text should not be empty.
  - Supported languages are [ar,en], got {lang}.
  - If id or Text = None, Not valid request.
* **500** : Server error.
  


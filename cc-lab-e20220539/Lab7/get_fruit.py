{
    "TableName": "Fruits",
    "Key": {
        "Name": {
            "S": "$input.params('name')"
        },
        "Color": {
            "S": "$input.params('color')"
        }
    }
}
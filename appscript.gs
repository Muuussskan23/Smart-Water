function doPost(e) {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName("Sheet1");
  var data = JSON.parse(e.postData.contents);
  sheet.appendRow([new Date(), data.level, data.percentage, data.usage, data.extra_usage, data.charges, data.flat_id || "", data.timestamp || "", data.email || "", data.source || ""]);
}

function checkUsageAndAlert() {
  var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName("Sheet1");
  var data = sheet.getDataRange().getValues();
  var alertsSheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName("Alerts");
  if (!alertsSheet) alertsSheet = SpreadsheetApp.getActiveSpreadsheet().insertSheet("Alerts");
  var lastCheckedRow = PropertiesService.getScriptProperties().getProperty("lastCheckedRow");
  var startRow = lastCheckedRow ? parseInt(lastCheckedRow, 10) + 1 : 2;
  for (var i = startRow; i < data.length; i++) {
    var row = data[i];
    var usage = row[3];
    var extraUsage = row[4];
    var charges = row[5];
    var email = row[8];
    var source = row[9];
    if (source == "flat" && extraUsage > 0) {
      MailApp.sendEmail(email, "Extra Water Usage Alert", "You have used " + usage + "L water, with " + extraUsage + "L extra. Additional charges: ₹" + charges);
      alertsSheet.appendRow([new Date(), email, usage, extraUsage, charges]);
    }
  }
  PropertiesService.getScriptProperties().setProperty("lastCheckedRow", data.length - 1);
}

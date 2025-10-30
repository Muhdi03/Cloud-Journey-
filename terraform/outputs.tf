output "web_app_default_hostname" {
  value = azurerm_linux_web_app.web.default_site_hostname
}

output "resource_group_name" {
  value = azurerm_resource_group.rg.name
}

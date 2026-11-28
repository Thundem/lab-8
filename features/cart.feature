Feature: Shopping Cart
  As a logged in user
  I want to add a product to the cart
  So that I can buy it later

  Scenario: Add a backpack to the cart
    Given I am logged in as "standard_user" with password "secret_sauce"
    When I add the backpack to the cart
    Then the cart badge should show 1

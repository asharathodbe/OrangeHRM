Feature: Validate the login feature

  Background:
    Given Launch the browser
    When Open the https://opensource-demo.orangehrmlive.com/ website
    Then The login portal has been opened

  Scenario Outline: Login with invalid credentials
    And Provide the username "<username>" and password "<password>"
    And Click on the Login button
    Then Login is failed and invalid credential error is displayed
    Then Close the browser

    Examples:
      | username | password |
      | abcd     | 1234     |
      | 35473    | afsdf    |
      | dummy    |          |

  @test
  @regression
  @uat
  Scenario: Login with empty username
    And Provide the password "admin123"
    And Click on the Login button
    Then Login is failed and empty username error is displayed
    Then Close the browser

  @regression
  Scenario: Login with empty password
    And Provide the username "Admin"
    And Click on the Login button
    Then Login is failed and empty password error is displayed
    Then Close the browser
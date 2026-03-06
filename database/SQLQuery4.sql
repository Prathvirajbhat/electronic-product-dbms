USE epdms1;
GO

CREATE PROCEDURE InsertOrderWithCustomer
    @customer_name NVARCHAR(100),
    @address NVARCHAR(255),
    @product_name NVARCHAR(100),
    @quantity INT,
    @payment_mode NVARCHAR(50)
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @customer_id INT;
    DECLARE @product_id INT;
    DECLARE @price DECIMAL(10, 2);
    DECLARE @total_price DECIMAL(10, 2);

    -- Check if customer exists
    SELECT @customer_id = customer_id 
    FROM Customers 
    WHERE TRIM(LOWER(name)) = TRIM(LOWER(@customer_name));

    -- If not, insert and get new ID
    IF @customer_id IS NULL
    BEGIN
        INSERT INTO Customers (name, address)
        VALUES (@customer_name, @address);

        SET @customer_id = SCOPE_IDENTITY();
    END

    -- Get product ID and price
    SELECT @product_id = product_id, @price = price 
    FROM Products 
    WHERE name = @product_name;

    SET @total_price = @price * @quantity;

    -- Insert into Orders
    INSERT INTO Orders (customer_id, product_id, quantity, total_price, payment_mode)
    VALUES (@customer_id, @product_id, @quantity, @total_price, @payment_mode);
END;

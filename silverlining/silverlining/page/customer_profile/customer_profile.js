frappe.pages['customer-profile'].on_page_load = function(wrapper) {
    frappe.ui.make_app_page({
        parent: wrapper,
        title: __('Customer Profile'),
        single_column: true
    });

    wrapper.CustomerDashboard = new erpnext.CustomerDashboard(wrapper);

    frappe.breadcrumbs.add("Selling");
}

erpnext.CustomerDashboard = class CustomerDashboard {
    constructor(wrapper) {
        this.wrapper = wrapper;
        this.setup_filters();
        this.setup_events();
    }

    setup_filters() {
        let me = this;

        // Load HTML content from a separate file
        $.get('path/to/your/html/file.html', function(htmlContent) {
            // Append the loaded HTML content to the wrapper's page content
            $(me.wrapper).find('.page-content').append(htmlContent);

            // Setup event handlers or other actions after appending HTML
            me.setup_events();
        });
    }

    setup_events() {
        // Add event listeners for dynamically loaded elements
        // For example:
        $(this.wrapper).find('.some-button').on('click', function() {
            // Handle button click
        });
    }
}

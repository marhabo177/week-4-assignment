def calculate_tickets_value(ticket_type, tickets_resolved, priority_level):
    value = 0
    if ticket_type == "technical":
        if priority_level == "low":
            value = 20*tickets_resolved

        if priority_level == "medium":
            value = 35*tickets_resolved
        if priority_level == "high":
            value = 55*tickets_resolved
    elif ticket_type == "billing":
        if priority_level == "low":
            value = 15*tickets_resolved
        if priority_level == "medium":
            value = 25*tickets_resolved
        if priority_level == "high":
            value = 40*tickets_resolved
    elif ticket_type == "general":
        if priority_level == "low":
            value = 10*tickets_resolved
        if priority_level == "medium":
            value = 18*tickets_resolved
        if priority_level == "high":
            value = 28*tickets_resolved
    return value
        
def calculate_resolution_efficiency(agent_quarters, baseline_tickets, resolved_tickets):
    expected_tickets = 1000 + (agent_quarters * 100)
    ticket_capacity = expected_tickets - baseline_tickets
    efficiency_percentage = (resolved_tickets - baseline_tickets) / ticket_capacity * 100 
    return efficiency_percentage
    
def determine_performance_level(efficiency_percent):
    if efficiency_percent < 50: 
        level = "Developing Level"
    elif 50<=efficiency_percent<60:
         level = "Competent Level"
    elif 60<=efficiency_percent<70: 
        level = "Proficient Level"
    elif 70<=efficiency_percent<85:
        level = "Advanced Level"
    else:
        level = "Expert Level"
    return level 

def calculate_performance_bonus(value, tickets, level_multiplier):
    base_bonus = value * 0.05 + tickets * 2
    if level_multiplier == "Developing Level":
        multiplier = 0.5
    elif level_multiplier == "Competent Level":
        multiplier = 1.0
    elif level_multiplier == "Proficient Level":
        multiplier = 1.2 
    elif level_multiplier == "Advanced Level":
        multiplier = 1.5
    else:
        multiplier = 1.8 
    final_bonus = base_bonus * multiplier
    return round(final_bonus, 1)

def needs_additional_training(service_weeks, total_tickets, avg_efficiency):
    if service_weeks >= 6 and avg_efficiency < 50:
      return True
    elif total_tickets < 100 and avg_efficiency < 60:
        return True
    elif service_weeks >= 4 and avg_efficiency < 40:
        return True 
    else:
        return False
    
print("CUSTOMER SERVICE QUALITY MONITOR")

def generate_quality_report(agent_name, ticket_type, tickets, priority_level, agent_quarters, baseline_tickets, resolved_tickets, service_weeks):
    print('========================================')
    print(f'Quality Report for: {agent_name}')
    print('----------------------------------------')
    print(f'Ticket Type: {ticket_type}')
    print(f'Tickets Resolved: {tickets}')
    print(f'Priority Level: {priority_level}')
    ticket_value = calculate_tickets_value(ticket_type, tickets, priority_level)
    print(f'Tickets Value: ${ticket_value}')
    print(f'Efficiency Analysis:')
    print(f'  Experience: {agent_quarters} quarters, Baseline: {baseline_tickets}, Resolved Tickets:  {resolved_tickets}')
    efficiency = calculate_resolution_efficiency(agent_quarters, baseline_tickets, resolved_tickets)
    print(f'  Efficiency: {efficiency:.1f}%')
    performance_level = determine_performance_level(efficiency)
    print(f'  Performance Level: {performance_level}')
    performance_bonus = calculate_performance_bonus(ticket_value, tickets, performance_level) 
    print(f'Performance Bonus: ${performance_bonus}')
    print(f'Service Weeks: {service_weeks}')
    additional_training = needs_additional_training(service_weeks, tickets, efficiency)
    print(f'Additional Training Needed: {'Yes' if additional_training else 'No'}')
    print()
generate_quality_report('Harper', 'technical', 45, 'high', 3, 800, 1150, 3)
generate_quality_report('Indigo', 'billing', 60, 'medium', 5, 900, 1300, 5)
generate_quality_report('Jesse', 'general', 30, 'low', 8, 850, 950, 7)
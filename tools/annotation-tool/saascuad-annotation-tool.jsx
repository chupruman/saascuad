import React, { useState, useEffect } from 'react';
import { ChevronRight, ChevronLeft, Save, Upload, Download, Tag, FileText, DollarSign, Calendar, AlertCircle, Check, X } from 'lucide-react';

// ============================================================================
// SaaSCUAD Contract Annotation Tool
// A professional interface for labeling SaaS pricing in contracts
// ============================================================================

const PRICING_CATEGORIES = [
  { id: 'base_license_fee', name: 'Base License Fee', icon: DollarSign, color: '#2563eb' },
  { id: 'platform_fee', name: 'Platform Fee', icon: DollarSign, color: '#7c3aed' },
  { id: 'implementation_fee', name: 'Implementation Fee', icon: DollarSign, color: '#dc2626' },
  { id: 'volume_discount', name: 'Volume Discount', icon: Tag, color: '#059669' },
  { id: 'multi_year_discount', name: 'Multi-Year Discount', icon: Calendar, color: '#0891b2' },
  { id: 'total_effective_discount', name: 'Total Effective Discount', icon: Tag, color: '#16a34a' },
  { id: 'contract_term', name: 'Contract Term', icon: Calendar, color: '#ea580c' },
  { id: 'payment_terms', name: 'Payment Terms', icon: DollarSign, color: '#8b5cf6' },
  { id: 'auto_renewal_terms', name: 'Auto-Renewal', icon: Calendar, color: '#ca8a04' },
  { id: 'minimum_commitment', name: 'Minimum Commitment', icon: AlertCircle, color: '#dc2626' },
  { id: 'professional_services_rate', name: 'Professional Services', icon: DollarSign, color: '#0891b2' },
];

const SaaSCUADAnnotationTool = () => {
  const [contractText, setContractText] = useState('');
  const [annotations, setAnnotations] = useState([]);
  const [selectedCategory, setSelectedCategory] = useState(null);
  const [selection, setSelection] = useState(null);
  const [contractMetadata, setContractMetadata] = useState({
    vendor: '',
    contractType: '',
    companySize: '',
    industry: '',
    contractDate: '',
    totalValue: ''
  });
  const [showAnnotationForm, setShowAnnotationForm] = useState(false);
  const [currentAnnotation, setCurrentAnnotation] = useState(null);
  const [sampleContractLoaded, setSampleContractLoaded] = useState(false);

  // Load sample contract for demo
  const loadSampleContract = () => {
    const sampleText = `SALESFORCE SUBSCRIPTION AGREEMENT

This Agreement is entered into as of March 15, 2024 ("Effective Date"), between Salesforce.com, Inc. ("Salesforce") and Acme Financial Services, Inc. ("Customer").

1. SUBSCRIPTION SERVICES

Customer subscribes to Sales Cloud Enterprise Edition for 750 named users at $165 per user per month, billed annually in advance.

2. PRICING AND DISCOUNTS

2.1 List Price: The standard list price for Sales Cloud Enterprise Edition is $200 per user per month.

2.2 Volume Discount: Customer qualifies for a 5% volume discount based on subscription of 500+ users.

2.3 Multi-Year Commitment: Customer receives an additional 8% discount for committing to a 36-month initial term.

2.4 Total Effective Discount: The final negotiated pricing of $165/user/month represents a 17.5% discount from list price.

3. CONTRACT TERM AND RENEWAL

3.1 Initial Term: The initial subscription term is 36 months commencing on the Effective Date.

3.2 Auto-Renewal: This Agreement will automatically renew for successive 12-month periods unless either party provides written notice of non-renewal at least 90 days prior to the end of the then-current term.

3.3 Price Protection: Pricing is fixed for the initial 36-month term. Upon renewal, pricing may increase by no more than 5% annually.

4. PAYMENT TERMS

Customer will pay the annual subscription fee within 30 days of invoice date. Total annual fee: $1,485,000 ($165 x 750 users x 12 months).

5. MINIMUM COMMITMENT

Customer commits to maintain a minimum of 500 user subscriptions throughout the contract term, with quarterly true-up reconciliation.

6. IMPLEMENTATION SERVICES

One-time implementation fee of $25,000 payable upon project completion. Includes up to 40 hours of professional services at standard rate of $250/hour.

7. PREMIUM SUPPORT

Customer subscribes to Premier Success Plan at $15,000 annually, providing 24/7 support with 1-hour response time for P1 issues and a dedicated Customer Success Manager.`;

    setContractText(sampleText);
    setContractMetadata({
      vendor: 'Salesforce',
      contractType: 'Sales Cloud Enterprise',
      companySize: '750 employees',
      industry: 'Financial Services',
      contractDate: '2024-03-15',
      totalValue: '$3,186,000'
    });
    setSampleContractLoaded(true);
  };

  // Handle text selection
  const handleTextSelection = () => {
    const selectedText = window.getSelection().toString().trim();
    if (selectedText && selectedCategory) {
      setSelection({
        text: selectedText,
        category: selectedCategory
      });
      setShowAnnotationForm(true);
      setCurrentAnnotation({
        text: selectedText,
        categoryId: selectedCategory.id,
        extractedValues: {}
      });
    }
  };

  // Add annotation
  const saveAnnotation = () => {
    if (currentAnnotation) {
      setAnnotations([...annotations, {
        id: Date.now(),
        ...currentAnnotation,
        timestamp: new Date().toISOString()
      }]);
      setShowAnnotationForm(false);
      setCurrentAnnotation(null);
      setSelection(null);
    }
  };

  // Delete annotation
  const deleteAnnotation = (id) => {
    setAnnotations(annotations.filter(a => a.id !== id));
  };

  // Export annotations
  const exportAnnotations = () => {
    const exportData = {
      metadata: contractMetadata,
      contract_text: contractText,
      annotations: annotations,
      exported_at: new Date().toISOString()
    };
    
    const blob = new Blob([JSON.stringify(exportData, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `saascuad_${contractMetadata.vendor || 'contract'}_${Date.now()}.json`;
    a.click();
  };

  // Highlight annotated text
  const highlightText = (text) => {
    let highlightedText = text;
    annotations.forEach(annotation => {
      const category = PRICING_CATEGORIES.find(c => c.id === annotation.categoryId);
      if (category && highlightedText.includes(annotation.text)) {
        highlightedText = highlightedText.replace(
          annotation.text,
          `<mark style="background-color: ${category.color}20; border-bottom: 2px solid ${category.color}; cursor: pointer;" title="${category.name}">${annotation.text}</mark>`
        );
      }
    });
    return highlightedText;
  };

  return (
    <div style={{
      minHeight: '100vh',
      background: 'linear-gradient(135deg, #0f172a 0%, #1e293b 100%)',
      color: '#f1f5f9',
      fontFamily: '"Space Grotesk", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif',
      padding: '2rem'
    }}>
      {/* Header */}
      <header style={{
        marginBottom: '2rem',
        borderBottom: '2px solid #334155',
        paddingBottom: '1.5rem'
      }}>
        <h1 style={{
          fontSize: '2.5rem',
          fontWeight: '700',
          margin: 0,
          background: 'linear-gradient(135deg, #3b82f6 0%, #8b5cf6 100%)',
          WebkitBackgroundClip: 'text',
          WebkitTextFillColor: 'transparent',
          backgroundClip: 'text',
          letterSpacing: '-0.02em'
        }}>
          SaaSCUAD Annotation Tool
        </h1>
        <p style={{
          margin: '0.5rem 0 0 0',
          color: '#94a3b8',
          fontSize: '1.1rem'
        }}>
          Collaborative platform for labeling SaaS contract pricing data
        </p>
      </header>

      {/* Main Content */}
      <div style={{ display: 'grid', gridTemplateColumns: '300px 1fr 350px', gap: '1.5rem' }}>
        
        {/* Left Sidebar - Categories */}
        <div>
          <div style={{
            background: '#1e293b',
            borderRadius: '12px',
            padding: '1.5rem',
            border: '1px solid #334155'
          }}>
            <h3 style={{
              margin: '0 0 1rem 0',
              fontSize: '1.2rem',
              fontWeight: '600',
              color: '#f1f5f9'
            }}>
              Pricing Categories
            </h3>
            
            <div style={{ display: 'flex', flexDirection: 'column', gap: '0.5rem' }}>
              {PRICING_CATEGORIES.map(category => {
                const Icon = category.icon;
                const isSelected = selectedCategory?.id === category.id;
                return (
                  <button
                    key={category.id}
                    onClick={() => setSelectedCategory(category)}
                    style={{
                      display: 'flex',
                      alignItems: 'center',
                      gap: '0.75rem',
                      padding: '0.75rem',
                      background: isSelected ? `${category.color}20` : '#0f172a',
                      border: `2px solid ${isSelected ? category.color : '#334155'}`,
                      borderRadius: '8px',
                      color: isSelected ? category.color : '#cbd5e1',
                      cursor: 'pointer',
                      transition: 'all 0.2s ease',
                      fontSize: '0.9rem',
                      fontWeight: isSelected ? '600' : '500',
                      textAlign: 'left'
                    }}
                    onMouseEnter={(e) => {
                      if (!isSelected) {
                        e.currentTarget.style.background = '#1e293b';
                        e.currentTarget.style.borderColor = category.color;
                      }
                    }}
                    onMouseLeave={(e) => {
                      if (!isSelected) {
                        e.currentTarget.style.background = '#0f172a';
                        e.currentTarget.style.borderColor = '#334155';
                      }
                    }}
                  >
                    <Icon size={18} />
                    <span>{category.name}</span>
                  </button>
                );
              })}
            </div>

            {selectedCategory && (
              <div style={{
                marginTop: '1rem',
                padding: '1rem',
                background: '#0f172a',
                borderRadius: '8px',
                border: `2px solid ${selectedCategory.color}`
              }}>
                <p style={{
                  margin: 0,
                  fontSize: '0.85rem',
                  color: '#94a3b8',
                  lineHeight: '1.5'
                }}>
                  <strong style={{ color: selectedCategory.color }}>Selected:</strong><br />
                  {selectedCategory.name}<br /><br />
                  <em>Highlight text in the contract to annotate.</em>
                </p>
              </div>
            )}
          </div>
        </div>

        {/* Center - Contract Text */}
        <div>
          <div style={{
            background: '#1e293b',
            borderRadius: '12px',
            padding: '2rem',
            border: '1px solid #334155',
            minHeight: '600px'
          }}>
            <div style={{
              display: 'flex',
              justifyContent: 'space-between',
              alignItems: 'center',
              marginBottom: '1.5rem'
            }}>
              <h3 style={{
                margin: 0,
                fontSize: '1.2rem',
                fontWeight: '600',
                color: '#f1f5f9'
              }}>
                Contract Text
              </h3>
              
              {!sampleContractLoaded && (
                <button
                  onClick={loadSampleContract}
                  style={{
                    display: 'flex',
                    alignItems: 'center',
                    gap: '0.5rem',
                    padding: '0.5rem 1rem',
                    background: '#3b82f6',
                    border: 'none',
                    borderRadius: '6px',
                    color: '#fff',
                    cursor: 'pointer',
                    fontSize: '0.9rem',
                    fontWeight: '600'
                  }}
                >
                  <Upload size={16} />
                  Load Sample Contract
                </button>
              )}
            </div>

            {contractText ? (
              <div
                onMouseUp={handleTextSelection}
                style={{
                  background: '#0f172a',
                  padding: '1.5rem',
                  borderRadius: '8px',
                  fontSize: '0.95rem',
                  lineHeight: '1.8',
                  color: '#e2e8f0',
                  whiteSpace: 'pre-wrap',
                  userSelect: 'text',
                  border: '1px solid #334155'
                }}
                dangerouslySetInnerHTML={{ __html: highlightText(contractText) }}
              />
            ) : (
              <div style={{
                display: 'flex',
                flexDirection: 'column',
                alignItems: 'center',
                justifyContent: 'center',
                height: '500px',
                color: '#64748b',
                textAlign: 'center'
              }}>
                <FileText size={64} style={{ marginBottom: '1rem', opacity: 0.3 }} />
                <p style={{ fontSize: '1.1rem', margin: 0 }}>No contract loaded</p>
                <p style={{ fontSize: '0.9rem', margin: '0.5rem 0 0 0' }}>
                  Upload a contract or load the sample to begin annotating
                </p>
              </div>
            )}
          </div>
        </div>

        {/* Right Sidebar - Metadata & Annotations */}
        <div>
          {/* Metadata */}
          <div style={{
            background: '#1e293b',
            borderRadius: '12px',
            padding: '1.5rem',
            border: '1px solid #334155',
            marginBottom: '1.5rem'
          }}>
            <h3 style={{
              margin: '0 0 1rem 0',
              fontSize: '1.2rem',
              fontWeight: '600',
              color: '#f1f5f9'
            }}>
              Contract Metadata
            </h3>
            
            <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
              {Object.entries(contractMetadata).map(([key, value]) => (
                <div key={key}>
                  <label style={{
                    display: 'block',
                    fontSize: '0.75rem',
                    color: '#94a3b8',
                    marginBottom: '0.25rem',
                    textTransform: 'uppercase',
                    letterSpacing: '0.05em'
                  }}>
                    {key.replace(/([A-Z])/g, ' $1').trim()}
                  </label>
                  <input
                    type="text"
                    value={value}
                    onChange={(e) => setContractMetadata({
                      ...contractMetadata,
                      [key]: e.target.value
                    })}
                    placeholder={`Enter ${key}`}
                    style={{
                      width: '100%',
                      padding: '0.5rem',
                      background: '#0f172a',
                      border: '1px solid #334155',
                      borderRadius: '6px',
                      color: '#e2e8f0',
                      fontSize: '0.9rem'
                    }}
                  />
                </div>
              ))}
            </div>
          </div>

          {/* Annotations List */}
          <div style={{
            background: '#1e293b',
            borderRadius: '12px',
            padding: '1.5rem',
            border: '1px solid #334155'
          }}>
            <div style={{
              display: 'flex',
              justifyContent: 'space-between',
              alignItems: 'center',
              marginBottom: '1rem'
            }}>
              <h3 style={{
                margin: 0,
                fontSize: '1.2rem',
                fontWeight: '600',
                color: '#f1f5f9'
              }}>
                Annotations ({annotations.length})
              </h3>
              
              {annotations.length > 0 && (
                <button
                  onClick={exportAnnotations}
                  style={{
                    display: 'flex',
                    alignItems: 'center',
                    gap: '0.5rem',
                    padding: '0.5rem 0.75rem',
                    background: '#059669',
                    border: 'none',
                    borderRadius: '6px',
                    color: '#fff',
                    cursor: 'pointer',
                    fontSize: '0.85rem',
                    fontWeight: '600'
                  }}
                >
                  <Download size={14} />
                  Export
                </button>
              )}
            </div>

            <div style={{
              display: 'flex',
              flexDirection: 'column',
              gap: '0.75rem',
              maxHeight: '400px',
              overflowY: 'auto'
            }}>
              {annotations.length === 0 ? (
                <p style={{
                  color: '#64748b',
                  fontSize: '0.9rem',
                  textAlign: 'center',
                  padding: '2rem 0'
                }}>
                  No annotations yet. Select a category and highlight text to begin.
                </p>
              ) : (
                annotations.map(annotation => {
                  const category = PRICING_CATEGORIES.find(c => c.id === annotation.categoryId);
                  return (
                    <div
                      key={annotation.id}
                      style={{
                        padding: '0.75rem',
                        background: '#0f172a',
                        borderLeft: `4px solid ${category.color}`,
                        borderRadius: '6px',
                        fontSize: '0.85rem'
                      }}
                    >
                      <div style={{
                        display: 'flex',
                        justifyContent: 'space-between',
                        alignItems: 'start',
                        marginBottom: '0.5rem'
                      }}>
                        <span style={{
                          color: category.color,
                          fontWeight: '600',
                          fontSize: '0.8rem'
                        }}>
                          {category.name}
                        </span>
                        <button
                          onClick={() => deleteAnnotation(annotation.id)}
                          style={{
                            background: 'none',
                            border: 'none',
                            color: '#ef4444',
                            cursor: 'pointer',
                            padding: 0
                          }}
                        >
                          <X size={16} />
                        </button>
                      </div>
                      <p style={{
                        margin: 0,
                        color: '#cbd5e1',
                        lineHeight: '1.4',
                        fontSize: '0.85rem'
                      }}>
                        "{annotation.text.substring(0, 80)}{annotation.text.length > 80 ? '...' : ''}"
                      </p>
                    </div>
                  );
                })
              )}
            </div>
          </div>
        </div>
      </div>

      {/* Annotation Form Modal */}
      {showAnnotationForm && currentAnnotation && (
        <div style={{
          position: 'fixed',
          top: 0,
          left: 0,
          right: 0,
          bottom: 0,
          background: 'rgba(15, 23, 42, 0.8)',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          zIndex: 1000,
          backdropFilter: 'blur(4px)'
        }}>
          <div style={{
            background: '#1e293b',
            borderRadius: '12px',
            padding: '2rem',
            maxWidth: '600px',
            width: '90%',
            border: '1px solid #334155'
          }}>
            <h3 style={{
              margin: '0 0 1.5rem 0',
              fontSize: '1.5rem',
              fontWeight: '600',
              color: '#f1f5f9'
            }}>
              Add Annotation
            </h3>

            <div style={{ marginBottom: '1.5rem' }}>
              <label style={{
                display: 'block',
                fontSize: '0.85rem',
                color: '#94a3b8',
                marginBottom: '0.5rem',
                fontWeight: '600'
              }}>
                Selected Text
              </label>
              <div style={{
                padding: '1rem',
                background: '#0f172a',
                borderRadius: '6px',
                color: '#e2e8f0',
                fontSize: '0.9rem',
                lineHeight: '1.6',
                border: '1px solid #334155'
              }}>
                {currentAnnotation.text}
              </div>
            </div>

            <div style={{ marginBottom: '1.5rem' }}>
              <label style={{
                display: 'block',
                fontSize: '0.85rem',
                color: '#94a3b8',
                marginBottom: '0.5rem',
                fontWeight: '600'
              }}>
                Category
              </label>
              <div style={{
                padding: '0.75rem',
                background: selectedCategory.color + '20',
                borderRadius: '6px',
                color: selectedCategory.color,
                fontSize: '0.95rem',
                fontWeight: '600',
                border: `2px solid ${selectedCategory.color}`
              }}>
                {selectedCategory.name}
              </div>
            </div>

            <div style={{
              display: 'flex',
              gap: '1rem',
              justifyContent: 'flex-end'
            }}>
              <button
                onClick={() => {
                  setShowAnnotationForm(false);
                  setCurrentAnnotation(null);
                }}
                style={{
                  padding: '0.75rem 1.5rem',
                  background: '#334155',
                  border: 'none',
                  borderRadius: '6px',
                  color: '#fff',
                  cursor: 'pointer',
                  fontSize: '0.95rem',
                  fontWeight: '600'
                }}
              >
                Cancel
              </button>
              <button
                onClick={saveAnnotation}
                style={{
                  display: 'flex',
                  alignItems: 'center',
                  gap: '0.5rem',
                  padding: '0.75rem 1.5rem',
                  background: '#3b82f6',
                  border: 'none',
                  borderRadius: '6px',
                  color: '#fff',
                  cursor: 'pointer',
                  fontSize: '0.95rem',
                  fontWeight: '600'
                }}
              >
                <Check size={18} />
                Save Annotation
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default SaaSCUADAnnotationTool;

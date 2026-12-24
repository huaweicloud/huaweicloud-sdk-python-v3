# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateListenerOption:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'admin_state_up': 'bool',
        'client_ca_tls_container_ref': 'str',
        'default_pool_id': 'str',
        'default_tls_container_ref': 'str',
        'description': 'str',
        'http2_enable': 'bool',
        'insert_headers': 'ListenerInsertHeaders',
        'name': 'str',
        'sni_container_refs': 'list[str]',
        'sni_match_algo': 'str',
        'tls_ciphers_policy': 'str',
        'security_policy_id': 'str',
        'enable_member_retry': 'bool',
        'member_timeout': 'int',
        'client_timeout': 'int',
        'keepalive_timeout': 'int',
        'ipgroup': 'UpdateListenerIpGroupOption',
        'transparent_client_ip_enable': 'bool',
        'proxy_protocol_enable': 'bool',
        'enhance_l7policy_enable': 'bool',
        'quic_config': 'UpdateListenerQuicConfigOption',
        'protection_status': 'str',
        'protection_reason': 'str',
        'gzip_enable': 'bool',
        'ssl_early_data_enable': 'bool',
        'cps': 'int',
        'connection': 'int',
        'nat64_enable': 'bool'
    }

    attribute_map = {
        'admin_state_up': 'admin_state_up',
        'client_ca_tls_container_ref': 'client_ca_tls_container_ref',
        'default_pool_id': 'default_pool_id',
        'default_tls_container_ref': 'default_tls_container_ref',
        'description': 'description',
        'http2_enable': 'http2_enable',
        'insert_headers': 'insert_headers',
        'name': 'name',
        'sni_container_refs': 'sni_container_refs',
        'sni_match_algo': 'sni_match_algo',
        'tls_ciphers_policy': 'tls_ciphers_policy',
        'security_policy_id': 'security_policy_id',
        'enable_member_retry': 'enable_member_retry',
        'member_timeout': 'member_timeout',
        'client_timeout': 'client_timeout',
        'keepalive_timeout': 'keepalive_timeout',
        'ipgroup': 'ipgroup',
        'transparent_client_ip_enable': 'transparent_client_ip_enable',
        'proxy_protocol_enable': 'proxy_protocol_enable',
        'enhance_l7policy_enable': 'enhance_l7policy_enable',
        'quic_config': 'quic_config',
        'protection_status': 'protection_status',
        'protection_reason': 'protection_reason',
        'gzip_enable': 'gzip_enable',
        'ssl_early_data_enable': 'ssl_early_data_enable',
        'cps': 'cps',
        'connection': 'connection',
        'nat64_enable': 'nat64_enable'
    }

    def __init__(self, admin_state_up=None, client_ca_tls_container_ref=None, default_pool_id=None, default_tls_container_ref=None, description=None, http2_enable=None, insert_headers=None, name=None, sni_container_refs=None, sni_match_algo=None, tls_ciphers_policy=None, security_policy_id=None, enable_member_retry=None, member_timeout=None, client_timeout=None, keepalive_timeout=None, ipgroup=None, transparent_client_ip_enable=None, proxy_protocol_enable=None, enhance_l7policy_enable=None, quic_config=None, protection_status=None, protection_reason=None, gzip_enable=None, ssl_early_data_enable=None, cps=None, connection=None, nat64_enable=None):
        r"""UpdateListenerOption

        The model defined in huaweicloud sdk

        :param admin_state_up: **参数解释**： 监听器的管理状态。  **约束限制**： 只支持更新为true。  **取值范围**： 不涉及  **默认取值**： 不涉及 [不支持该字段，请勿使用。](tag:dt,hcso_dt)
        :type admin_state_up: bool
        :param client_ca_tls_container_ref: **参数解释**： 监听器使用的CA证书ID。获取方式请参见[查询证书列表](ListCertificates.xml)  **约束限制**： - 当且仅当type&#x3D;client时，才会使用该字段对应的证书。 - 监听器协议为QUIC时不支持该字段。  **取值范围**： 不涉及  **默认取值**： 不涉及  [不支持QUIC。](tag:tm,hws_eu,g42,hk_g42,hcso_dt,dt)
        :type client_ca_tls_container_ref: str
        :param default_pool_id: **参数解释**： 监听器的默认后端服务器组ID。当请求没有匹配的转发策略时，转发到默认后端服务器组上处理。获取方式请参见[查询后端服务器组列表](ListPools.xml)。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及
        :type default_pool_id: str
        :param default_tls_container_ref: **参数解释**： 监听器使用的服务器证书ID。  **约束限制**： 当监听器协议为HTTPS时，该字段必传，且对应的证书的type必须是server类型。  **取值范围**： 不涉及  **默认取值**： 不涉及
        :type default_tls_container_ref: str
        :param description: **参数解释**： 监听器的描述信息。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及
        :type description: str
        :param http2_enable: **参数解释**： 客户端与LB之间的HTTPS请求的HTTP2功能的开启状态。 开启后，可提升客户端与LB间的访问性能，但LB与后端服务器间仍采用HTTP1.X协议。  **约束限制**： - 仅HTTPS协议监听器有效。 - QUIC监听器不能设置该字段，固定返回为true。 - 其他协议的监听器可设置该字段但无效，无论取值如何都不影响监听器正常运行。  **取值范围**： 不涉及  **默认取值**： 不涉及  [不支持QUIC。](tag:tm,hws_eu,g42,hk_g42,hcso_dt,dt)
        :type http2_enable: bool
        :param insert_headers: 
        :type insert_headers: :class:`huaweicloudsdkelb.v3.ListenerInsertHeaders`
        :param name: **参数解释**： 监听器的名称。  **约束限制**： 若名称为空，则在控制台的监听器列表无法选择并查看监听器详情。  **取值范围**： 不涉及  **默认取值**： 不涉及
        :type name: str
        :param sni_container_refs: **参数解释**： 监听器使用的SNI证书（带域名的服务器证书）ID列表。  **约束限制**： - QUIC监听器仅支持RSA证书。 - 列表对应的所有SNI证书的域名不允许存在重复。 - 列表对应的所有SNI证书的域名总数不超过200。  **取值范围**： 不涉及  **默认取值**： 不涉及  [不支持QUIC。](tag:tm,hws_eu,g42,hk_g42,hcso_dt,dt)
        :type sni_container_refs: list[str]
        :param sni_match_algo: **参数解释**： 监听器使用的SNI证书泛域名匹配方式。  **约束限制**： 不涉及  **取值范围**： - longest_suffix表示最长尾缀匹配。 - wildcard表示标准域名分级匹配。  **默认取值**： wildcard。
        :type sni_match_algo: str
        :param tls_ciphers_policy: **参数解释**： 监听器使用的安全策略。  [**约束限制**： - 仅对HTTPS协议类型的监听器且关联LB为独享型时有效。 - QUIC监听器不支持该字段。 - 若同时设置了security_policy_id和tls_ciphers_policy，则仅security_policy_id生效。 - 加密套件的优先顺序为ecc套件、rsa套件、tls1.3协议的套件（既支持ecc又支持rsa） ](tag:hws,hws_hk,hws_eu,ocb,tlf,ctc,hcso,ct,sbc,g42,tm,cmcc,hk_g42,dt)  [**约束限制**： - 仅对HTTPS协议类型的监听器有效](tag:hcso_dt)  [**取值范围**：](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-0-inherit：兼容所有OpenSSL支持的TLS协议版本和加密套件，客户端优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-0：支持TLS1.0及以上协议版本和常见加密套件，客户端优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-1：支持TLS1.1及以上协议版本和常见加密套件，客户端优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-2：支持TLS1.2及以上协议版本和常见加密套件，客户端优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-2-strict：仅支持TLS1.2及以上协议版本和部分加密套件（不含CBC算法套件），服务器优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-2-fs：支持TLS1.2及以上协议版本和带PFS（完全前向安全）的加密套件，服务器优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-0-with-1-3：兼容TLS1.0及以上协议版本，同时支持TLS1.3协议。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-2-fs-with-1-3：支持TLS1.2及以上协议版本和带PFS的加密套件，同时支持TLS1.3协议，服务器优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - hybrid-policy-1-0：开放所有算法套件，兼容TLS1.0及以上协议版本，同时支持TLS1.3协议。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-2-strict-no-cbc：支持TLS1.2及以上协议版本，且不含CBC算法的套件。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt)  [**取值范围**：](tag:hws_eu,g42,hk_g42,hcso_dt) [ - tls-1-0：支持TLS1.0及以上协议版本和常见加密套件，客户端优先。](tag:hws_eu,g42,hk_g42,hcso_dt) [ - tls-1-1：支持TLS1.1及以上协议版本和常见加密套件，客户端优先。](tag:hws_eu,g42,hk_g42,hcso_dt) [ - tls-1-2：支持TLS1.2及以上协议版本和常见加密套件，客户端优先。](tag:hws_eu,g42,hk_g42,hcso_dt) [ - tls-1-2-strict：仅支持TLS1.2及以上协议版本和部分加密套件（不含CBC算法套件），服务器优先。](tag:hws_eu,g42,hk_g42,hcso_dt)  **默认取值**： tls-1-2  [不支持tls1.3协议的套件。](tag:tm,hws_eu,g42,hk_g42)
        :type tls_ciphers_policy: str
        :param security_policy_id: **参数解释**： 自定义安全策略的ID。获取方式请参见[查询自定义安全策略列表](ListSecurityPolicies.xml)。  [**约束限制**： - 仅对HTTPS协议类型的监听器且关联LB为独享型时有效。 - 若同时设置了security_policy_id和tls_ciphers_policy，则仅security_policy_id生效。 - 加密套件的优先顺序为ecc套件、rsa套件、tls1.3协议的套件（既支持ecc又支持rsa） ](tag:hws,hws_hk,hws_eu,ocb,ctc,hcso,g42,tm,cmcc,hk_g42,dt)  [**约束限制**： - 仅对HTTPS协议类型的监听器有效](tag:hcso_dt)  **取值范围**： 不涉及  **默认取值**： 不涉及  [不支持tls1.3协议的套件。](tag:hws_eu,g42,hk_g42)
        :type security_policy_id: str
        :param enable_member_retry: **参数解释**： 是否开启后端服务器的重试。  [**约束限制**： - 若关联是共享型LB，仅在protocol为HTTP、TERMINATED_HTTPS时才能传入该字段。 - 若关联是独享型LB，仅在protocol为HTTP、HTTPS和QUIC时才能传入该字段。 ](tag:hws,hws_hk,ocb,ctc,hcs,g42,tm,cmcc,hk_g42,hws_ocb,hk_vdf,srg,fcs,dt)  [**约束限制**： - 仅在protocol为HTTP、HTTPS时才能传入该字段。](tag:hws_eu,hcso_dt)  **取值范围**： true 开启重试；false 不开启重试。  **默认取值**： 不涉及。  [不支持QUIC。](tag:tm,hws_eu,g42,hk_g42,hcso_dt,dt)
        :type enable_member_retry: bool
        :param member_timeout: **参数解释**： 等待后端服务器响应超时时间，单位：秒。请求转发后端服务器后，在等待超时member_timeout时长没有响应，负载均衡将终止等待，并返回HTTP504错误码。  **约束限制**： 仅支持协议为HTTP/HTTPS的监听器。  **取值范围**： 1-300s。  **默认取值**： 不涉及
        :type member_timeout: int
        :param client_timeout: **参数解释**： 等待客户端请求超时时间，单位：秒。仅限协议为HTTP、HTTPS的监听器配置。  **约束限制**： TCP，UDP协议的监听器不支持此字段。  **取值范围**： 1-300s  **默认取值**： 不涉及
        :type client_timeout: int
        :param keepalive_timeout: **参数解释**： 客户端连接空闲超时时间，单位：秒。在超过keepalive_timeout时长一直没有请求，负载均衡会暂时中断当前连接，直到下一次请求时重新建立新的连接。  **约束限制**： 共享型实例的UDP监听器不支持此字段。  **取值范围**： - TCP、UDP和IP监听器：10-4000s。 - HTTP、HTTPS和TERMINATED_HTTPS监听器：0-4000s。  **默认取值**： 不涉及
        :type keepalive_timeout: int
        :param ipgroup: 
        :type ipgroup: :class:`huaweicloudsdkelb.v3.UpdateListenerIpGroupOption`
        :param transparent_client_ip_enable: **参数解释**： 是否透传客户端IP地址。开启后客户端IP地址将透传到后端服务器。 [仅作用于共享型LB的TCP/UDP监听器。  **约束限制**： - 开启特性后，ELB和后端服务器之间直接使用真实的IP访问。 - 开启特性后，不支持同一台服务器既作为后端服务器又作为客户端的场景。 - 开启特性后，不支持变更后端服务器规格。 ](tag:hws,hws_hk,ocb,ctc,hcs,g42,tm,cmcc,hk_g42,hws_ocb,hk_vdf,srg,fcs,dt)  **取值范围**： - 共享型LB的TCP/UDP监听器可设置为true或false，不传默认为false。 - 共享型LB的HTTP/HTTPS监听器只支持设置为true，不传默认为true。 - 独享型负载均衡器所有协议的监听器只支持设置为true，不传默认为true。  **默认取值**： 不涉及  [只设支持置为true，不传默认为true。](tag:hws_eu,hcso_dt)
        :type transparent_client_ip_enable: bool
        :param proxy_protocol_enable: **参数解释**： 是否开启proxy_protocol。 **约束限制**： 仅TLS和TCP协议监听器可指定，其他协议的监听器该字段不生效，proxy_protocol不开启。 **取值范围**： true 开启，false 不开启。 **默认取值**： false
        :type proxy_protocol_enable: bool
        :param enhance_l7policy_enable: **参数解释**： 是否开启高级转发策略功能。开启高级转发策略后，支持更灵活的转发策略和转发规则设置。 开启后支持如下场景： - 转发策略的action字段支持指定为REDIRECT_TO_URL,FIXED_RESPONSE，即支持URL重定向和响应固定的内容给客户端。 - 转发策略支持指定priority、redirect_url_config、fixed_response_config字段。 - 转发规则rule的type可以指定METHOD, HEADER, QUERY_STRING, SOURCE_IP这几种取值。 - 转发规则rule的type为HOST_NAME时，转发规则rule的value支持通配符*。 - 转发规则支持指定conditions字段。  **约束限制**： - 开启后不支持关闭。 - 开启高级转发策略后，监听器关联的转发策略的匹配优先级由转发策略的priority字段来决定，不再自动排序。具体说明详见转发策略的priority字段的说明。  **取值范围**： true开启，false不开启。  **默认取值**： false  [荷兰region不支持该字段，请勿使用。](tag:dt)
        :type enhance_l7policy_enable: bool
        :param quic_config: 
        :type quic_config: :class:`huaweicloudsdkelb.v3.UpdateListenerQuicConfigOption`
        :param protection_status: **参数解释**： 修改保护状态。  **约束限制**： 不涉及  **取值范围**： - nonProtection: 不保护 - consoleProtection: 控制台修改保护  **默认取值**： 不涉及
        :type protection_status: str
        :param protection_reason: **参数解释**： 设置保护的原因。作为protection_status的状态设置的原因。  **约束限制**： 仅当protection_status为consoleProtection时有效。  **取值范围**： 除&#39;&lt;&#39;和&#39;&gt;&#39;外通用Unicode字符集字符，最大255个字符。  **默认取值**： 不涉及
        :type protection_reason: str
        :param gzip_enable: **参数解释**： ELB是否开启gzip压缩。  [**约束限制**：仅HTTP/HTTPS类型监听器支持配置。](tag:tm,hws_eu,g42,hk_g42,hcso_dt,dt) [**约束限制**：仅HTTP/HTTPS/QUIC类型监听器支持配置。](tag:hws,hws_hk,hws_test,hcs,hcs_sm,hcso,hk_vdf,srg,fcs,fcs_vm,mix,ocb,ctc,cmcc,ct,sbc,hws_ocb,hk_sbc)  **取值范围**： 不涉及  **默认取值**： false
        :type gzip_enable: bool
        :param ssl_early_data_enable: **参数解释**： 监听器0-RTT能力开关。  **约束限制**： 仅HTTPS类型监听器支持配置，需要依赖TLSv1.3安全策略协议。开启 ssl_early_data 后，有重放攻击的风险，请谨慎开启。  **取值范围**： - true：开启监听器0-RTT能力。 - false：关闭监听器0-RTT能力。  **默认取值**： false
        :type ssl_early_data_enable: bool
        :param cps: **参数解释**： 监听器新建限速，单位：个/秒。  **约束限制**： 当该限速值大于LB的限速值时，以LB的限速值生效。  **取值范围**： 为0-1000000，单位：个/秒。  **默认取值**： 0，表示不限速。
        :type cps: int
        :param connection: **参数解释**： 监听器并发限速，单位：个。  **约束限制**： 当该限速值大于LB的限速值时，以LB的限速值生效。  **取值范围**： 为0-1000000，单位：个。  **默认取值**： 0，表示不限速。
        :type connection: int
        :param nat64_enable: **参数解释**： 监听器地址转换能力开关，可以实现客户端通过访问LB的IPv4或者IPv6地址，来访问IPv4后端和IPv6后端。  **约束限制**： 仅对于TCP、UDP协议类型的监听器生效，与transparent_client_ip_enable，获取客户端ip功能开关互斥，开启地址转换同时需要保证获取客户端ip功能关闭。  **取值范围**： - true：开启地址转换功能。 - false：关闭地址转换功能。  **默认取值**： false
        :type nat64_enable: bool
        """
        
        

        self._admin_state_up = None
        self._client_ca_tls_container_ref = None
        self._default_pool_id = None
        self._default_tls_container_ref = None
        self._description = None
        self._http2_enable = None
        self._insert_headers = None
        self._name = None
        self._sni_container_refs = None
        self._sni_match_algo = None
        self._tls_ciphers_policy = None
        self._security_policy_id = None
        self._enable_member_retry = None
        self._member_timeout = None
        self._client_timeout = None
        self._keepalive_timeout = None
        self._ipgroup = None
        self._transparent_client_ip_enable = None
        self._proxy_protocol_enable = None
        self._enhance_l7policy_enable = None
        self._quic_config = None
        self._protection_status = None
        self._protection_reason = None
        self._gzip_enable = None
        self._ssl_early_data_enable = None
        self._cps = None
        self._connection = None
        self._nat64_enable = None
        self.discriminator = None

        if admin_state_up is not None:
            self.admin_state_up = admin_state_up
        if client_ca_tls_container_ref is not None:
            self.client_ca_tls_container_ref = client_ca_tls_container_ref
        if default_pool_id is not None:
            self.default_pool_id = default_pool_id
        if default_tls_container_ref is not None:
            self.default_tls_container_ref = default_tls_container_ref
        if description is not None:
            self.description = description
        if http2_enable is not None:
            self.http2_enable = http2_enable
        if insert_headers is not None:
            self.insert_headers = insert_headers
        if name is not None:
            self.name = name
        if sni_container_refs is not None:
            self.sni_container_refs = sni_container_refs
        if sni_match_algo is not None:
            self.sni_match_algo = sni_match_algo
        if tls_ciphers_policy is not None:
            self.tls_ciphers_policy = tls_ciphers_policy
        if security_policy_id is not None:
            self.security_policy_id = security_policy_id
        if enable_member_retry is not None:
            self.enable_member_retry = enable_member_retry
        if member_timeout is not None:
            self.member_timeout = member_timeout
        if client_timeout is not None:
            self.client_timeout = client_timeout
        if keepalive_timeout is not None:
            self.keepalive_timeout = keepalive_timeout
        if ipgroup is not None:
            self.ipgroup = ipgroup
        if transparent_client_ip_enable is not None:
            self.transparent_client_ip_enable = transparent_client_ip_enable
        if proxy_protocol_enable is not None:
            self.proxy_protocol_enable = proxy_protocol_enable
        if enhance_l7policy_enable is not None:
            self.enhance_l7policy_enable = enhance_l7policy_enable
        if quic_config is not None:
            self.quic_config = quic_config
        if protection_status is not None:
            self.protection_status = protection_status
        if protection_reason is not None:
            self.protection_reason = protection_reason
        if gzip_enable is not None:
            self.gzip_enable = gzip_enable
        if ssl_early_data_enable is not None:
            self.ssl_early_data_enable = ssl_early_data_enable
        if cps is not None:
            self.cps = cps
        if connection is not None:
            self.connection = connection
        if nat64_enable is not None:
            self.nat64_enable = nat64_enable

    @property
    def admin_state_up(self):
        r"""Gets the admin_state_up of this UpdateListenerOption.

        **参数解释**： 监听器的管理状态。  **约束限制**： 只支持更新为true。  **取值范围**： 不涉及  **默认取值**： 不涉及 [不支持该字段，请勿使用。](tag:dt,hcso_dt)

        :return: The admin_state_up of this UpdateListenerOption.
        :rtype: bool
        """
        return self._admin_state_up

    @admin_state_up.setter
    def admin_state_up(self, admin_state_up):
        r"""Sets the admin_state_up of this UpdateListenerOption.

        **参数解释**： 监听器的管理状态。  **约束限制**： 只支持更新为true。  **取值范围**： 不涉及  **默认取值**： 不涉及 [不支持该字段，请勿使用。](tag:dt,hcso_dt)

        :param admin_state_up: The admin_state_up of this UpdateListenerOption.
        :type admin_state_up: bool
        """
        self._admin_state_up = admin_state_up

    @property
    def client_ca_tls_container_ref(self):
        r"""Gets the client_ca_tls_container_ref of this UpdateListenerOption.

        **参数解释**： 监听器使用的CA证书ID。获取方式请参见[查询证书列表](ListCertificates.xml)  **约束限制**： - 当且仅当type=client时，才会使用该字段对应的证书。 - 监听器协议为QUIC时不支持该字段。  **取值范围**： 不涉及  **默认取值**： 不涉及  [不支持QUIC。](tag:tm,hws_eu,g42,hk_g42,hcso_dt,dt)

        :return: The client_ca_tls_container_ref of this UpdateListenerOption.
        :rtype: str
        """
        return self._client_ca_tls_container_ref

    @client_ca_tls_container_ref.setter
    def client_ca_tls_container_ref(self, client_ca_tls_container_ref):
        r"""Sets the client_ca_tls_container_ref of this UpdateListenerOption.

        **参数解释**： 监听器使用的CA证书ID。获取方式请参见[查询证书列表](ListCertificates.xml)  **约束限制**： - 当且仅当type=client时，才会使用该字段对应的证书。 - 监听器协议为QUIC时不支持该字段。  **取值范围**： 不涉及  **默认取值**： 不涉及  [不支持QUIC。](tag:tm,hws_eu,g42,hk_g42,hcso_dt,dt)

        :param client_ca_tls_container_ref: The client_ca_tls_container_ref of this UpdateListenerOption.
        :type client_ca_tls_container_ref: str
        """
        self._client_ca_tls_container_ref = client_ca_tls_container_ref

    @property
    def default_pool_id(self):
        r"""Gets the default_pool_id of this UpdateListenerOption.

        **参数解释**： 监听器的默认后端服务器组ID。当请求没有匹配的转发策略时，转发到默认后端服务器组上处理。获取方式请参见[查询后端服务器组列表](ListPools.xml)。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及

        :return: The default_pool_id of this UpdateListenerOption.
        :rtype: str
        """
        return self._default_pool_id

    @default_pool_id.setter
    def default_pool_id(self, default_pool_id):
        r"""Sets the default_pool_id of this UpdateListenerOption.

        **参数解释**： 监听器的默认后端服务器组ID。当请求没有匹配的转发策略时，转发到默认后端服务器组上处理。获取方式请参见[查询后端服务器组列表](ListPools.xml)。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及

        :param default_pool_id: The default_pool_id of this UpdateListenerOption.
        :type default_pool_id: str
        """
        self._default_pool_id = default_pool_id

    @property
    def default_tls_container_ref(self):
        r"""Gets the default_tls_container_ref of this UpdateListenerOption.

        **参数解释**： 监听器使用的服务器证书ID。  **约束限制**： 当监听器协议为HTTPS时，该字段必传，且对应的证书的type必须是server类型。  **取值范围**： 不涉及  **默认取值**： 不涉及

        :return: The default_tls_container_ref of this UpdateListenerOption.
        :rtype: str
        """
        return self._default_tls_container_ref

    @default_tls_container_ref.setter
    def default_tls_container_ref(self, default_tls_container_ref):
        r"""Sets the default_tls_container_ref of this UpdateListenerOption.

        **参数解释**： 监听器使用的服务器证书ID。  **约束限制**： 当监听器协议为HTTPS时，该字段必传，且对应的证书的type必须是server类型。  **取值范围**： 不涉及  **默认取值**： 不涉及

        :param default_tls_container_ref: The default_tls_container_ref of this UpdateListenerOption.
        :type default_tls_container_ref: str
        """
        self._default_tls_container_ref = default_tls_container_ref

    @property
    def description(self):
        r"""Gets the description of this UpdateListenerOption.

        **参数解释**： 监听器的描述信息。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及

        :return: The description of this UpdateListenerOption.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this UpdateListenerOption.

        **参数解释**： 监听器的描述信息。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及

        :param description: The description of this UpdateListenerOption.
        :type description: str
        """
        self._description = description

    @property
    def http2_enable(self):
        r"""Gets the http2_enable of this UpdateListenerOption.

        **参数解释**： 客户端与LB之间的HTTPS请求的HTTP2功能的开启状态。 开启后，可提升客户端与LB间的访问性能，但LB与后端服务器间仍采用HTTP1.X协议。  **约束限制**： - 仅HTTPS协议监听器有效。 - QUIC监听器不能设置该字段，固定返回为true。 - 其他协议的监听器可设置该字段但无效，无论取值如何都不影响监听器正常运行。  **取值范围**： 不涉及  **默认取值**： 不涉及  [不支持QUIC。](tag:tm,hws_eu,g42,hk_g42,hcso_dt,dt)

        :return: The http2_enable of this UpdateListenerOption.
        :rtype: bool
        """
        return self._http2_enable

    @http2_enable.setter
    def http2_enable(self, http2_enable):
        r"""Sets the http2_enable of this UpdateListenerOption.

        **参数解释**： 客户端与LB之间的HTTPS请求的HTTP2功能的开启状态。 开启后，可提升客户端与LB间的访问性能，但LB与后端服务器间仍采用HTTP1.X协议。  **约束限制**： - 仅HTTPS协议监听器有效。 - QUIC监听器不能设置该字段，固定返回为true。 - 其他协议的监听器可设置该字段但无效，无论取值如何都不影响监听器正常运行。  **取值范围**： 不涉及  **默认取值**： 不涉及  [不支持QUIC。](tag:tm,hws_eu,g42,hk_g42,hcso_dt,dt)

        :param http2_enable: The http2_enable of this UpdateListenerOption.
        :type http2_enable: bool
        """
        self._http2_enable = http2_enable

    @property
    def insert_headers(self):
        r"""Gets the insert_headers of this UpdateListenerOption.

        :return: The insert_headers of this UpdateListenerOption.
        :rtype: :class:`huaweicloudsdkelb.v3.ListenerInsertHeaders`
        """
        return self._insert_headers

    @insert_headers.setter
    def insert_headers(self, insert_headers):
        r"""Sets the insert_headers of this UpdateListenerOption.

        :param insert_headers: The insert_headers of this UpdateListenerOption.
        :type insert_headers: :class:`huaweicloudsdkelb.v3.ListenerInsertHeaders`
        """
        self._insert_headers = insert_headers

    @property
    def name(self):
        r"""Gets the name of this UpdateListenerOption.

        **参数解释**： 监听器的名称。  **约束限制**： 若名称为空，则在控制台的监听器列表无法选择并查看监听器详情。  **取值范围**： 不涉及  **默认取值**： 不涉及

        :return: The name of this UpdateListenerOption.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this UpdateListenerOption.

        **参数解释**： 监听器的名称。  **约束限制**： 若名称为空，则在控制台的监听器列表无法选择并查看监听器详情。  **取值范围**： 不涉及  **默认取值**： 不涉及

        :param name: The name of this UpdateListenerOption.
        :type name: str
        """
        self._name = name

    @property
    def sni_container_refs(self):
        r"""Gets the sni_container_refs of this UpdateListenerOption.

        **参数解释**： 监听器使用的SNI证书（带域名的服务器证书）ID列表。  **约束限制**： - QUIC监听器仅支持RSA证书。 - 列表对应的所有SNI证书的域名不允许存在重复。 - 列表对应的所有SNI证书的域名总数不超过200。  **取值范围**： 不涉及  **默认取值**： 不涉及  [不支持QUIC。](tag:tm,hws_eu,g42,hk_g42,hcso_dt,dt)

        :return: The sni_container_refs of this UpdateListenerOption.
        :rtype: list[str]
        """
        return self._sni_container_refs

    @sni_container_refs.setter
    def sni_container_refs(self, sni_container_refs):
        r"""Sets the sni_container_refs of this UpdateListenerOption.

        **参数解释**： 监听器使用的SNI证书（带域名的服务器证书）ID列表。  **约束限制**： - QUIC监听器仅支持RSA证书。 - 列表对应的所有SNI证书的域名不允许存在重复。 - 列表对应的所有SNI证书的域名总数不超过200。  **取值范围**： 不涉及  **默认取值**： 不涉及  [不支持QUIC。](tag:tm,hws_eu,g42,hk_g42,hcso_dt,dt)

        :param sni_container_refs: The sni_container_refs of this UpdateListenerOption.
        :type sni_container_refs: list[str]
        """
        self._sni_container_refs = sni_container_refs

    @property
    def sni_match_algo(self):
        r"""Gets the sni_match_algo of this UpdateListenerOption.

        **参数解释**： 监听器使用的SNI证书泛域名匹配方式。  **约束限制**： 不涉及  **取值范围**： - longest_suffix表示最长尾缀匹配。 - wildcard表示标准域名分级匹配。  **默认取值**： wildcard。

        :return: The sni_match_algo of this UpdateListenerOption.
        :rtype: str
        """
        return self._sni_match_algo

    @sni_match_algo.setter
    def sni_match_algo(self, sni_match_algo):
        r"""Sets the sni_match_algo of this UpdateListenerOption.

        **参数解释**： 监听器使用的SNI证书泛域名匹配方式。  **约束限制**： 不涉及  **取值范围**： - longest_suffix表示最长尾缀匹配。 - wildcard表示标准域名分级匹配。  **默认取值**： wildcard。

        :param sni_match_algo: The sni_match_algo of this UpdateListenerOption.
        :type sni_match_algo: str
        """
        self._sni_match_algo = sni_match_algo

    @property
    def tls_ciphers_policy(self):
        r"""Gets the tls_ciphers_policy of this UpdateListenerOption.

        **参数解释**： 监听器使用的安全策略。  [**约束限制**： - 仅对HTTPS协议类型的监听器且关联LB为独享型时有效。 - QUIC监听器不支持该字段。 - 若同时设置了security_policy_id和tls_ciphers_policy，则仅security_policy_id生效。 - 加密套件的优先顺序为ecc套件、rsa套件、tls1.3协议的套件（既支持ecc又支持rsa） ](tag:hws,hws_hk,hws_eu,ocb,tlf,ctc,hcso,ct,sbc,g42,tm,cmcc,hk_g42,dt)  [**约束限制**： - 仅对HTTPS协议类型的监听器有效](tag:hcso_dt)  [**取值范围**：](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-0-inherit：兼容所有OpenSSL支持的TLS协议版本和加密套件，客户端优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-0：支持TLS1.0及以上协议版本和常见加密套件，客户端优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-1：支持TLS1.1及以上协议版本和常见加密套件，客户端优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-2：支持TLS1.2及以上协议版本和常见加密套件，客户端优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-2-strict：仅支持TLS1.2及以上协议版本和部分加密套件（不含CBC算法套件），服务器优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-2-fs：支持TLS1.2及以上协议版本和带PFS（完全前向安全）的加密套件，服务器优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-0-with-1-3：兼容TLS1.0及以上协议版本，同时支持TLS1.3协议。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-2-fs-with-1-3：支持TLS1.2及以上协议版本和带PFS的加密套件，同时支持TLS1.3协议，服务器优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - hybrid-policy-1-0：开放所有算法套件，兼容TLS1.0及以上协议版本，同时支持TLS1.3协议。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-2-strict-no-cbc：支持TLS1.2及以上协议版本，且不含CBC算法的套件。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt)  [**取值范围**：](tag:hws_eu,g42,hk_g42,hcso_dt) [ - tls-1-0：支持TLS1.0及以上协议版本和常见加密套件，客户端优先。](tag:hws_eu,g42,hk_g42,hcso_dt) [ - tls-1-1：支持TLS1.1及以上协议版本和常见加密套件，客户端优先。](tag:hws_eu,g42,hk_g42,hcso_dt) [ - tls-1-2：支持TLS1.2及以上协议版本和常见加密套件，客户端优先。](tag:hws_eu,g42,hk_g42,hcso_dt) [ - tls-1-2-strict：仅支持TLS1.2及以上协议版本和部分加密套件（不含CBC算法套件），服务器优先。](tag:hws_eu,g42,hk_g42,hcso_dt)  **默认取值**： tls-1-2  [不支持tls1.3协议的套件。](tag:tm,hws_eu,g42,hk_g42)

        :return: The tls_ciphers_policy of this UpdateListenerOption.
        :rtype: str
        """
        return self._tls_ciphers_policy

    @tls_ciphers_policy.setter
    def tls_ciphers_policy(self, tls_ciphers_policy):
        r"""Sets the tls_ciphers_policy of this UpdateListenerOption.

        **参数解释**： 监听器使用的安全策略。  [**约束限制**： - 仅对HTTPS协议类型的监听器且关联LB为独享型时有效。 - QUIC监听器不支持该字段。 - 若同时设置了security_policy_id和tls_ciphers_policy，则仅security_policy_id生效。 - 加密套件的优先顺序为ecc套件、rsa套件、tls1.3协议的套件（既支持ecc又支持rsa） ](tag:hws,hws_hk,hws_eu,ocb,tlf,ctc,hcso,ct,sbc,g42,tm,cmcc,hk_g42,dt)  [**约束限制**： - 仅对HTTPS协议类型的监听器有效](tag:hcso_dt)  [**取值范围**：](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-0-inherit：兼容所有OpenSSL支持的TLS协议版本和加密套件，客户端优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-0：支持TLS1.0及以上协议版本和常见加密套件，客户端优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-1：支持TLS1.1及以上协议版本和常见加密套件，客户端优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-2：支持TLS1.2及以上协议版本和常见加密套件，客户端优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-2-strict：仅支持TLS1.2及以上协议版本和部分加密套件（不含CBC算法套件），服务器优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-2-fs：支持TLS1.2及以上协议版本和带PFS（完全前向安全）的加密套件，服务器优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-0-with-1-3：兼容TLS1.0及以上协议版本，同时支持TLS1.3协议。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-2-fs-with-1-3：支持TLS1.2及以上协议版本和带PFS的加密套件，同时支持TLS1.3协议，服务器优先。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - hybrid-policy-1-0：开放所有算法套件，兼容TLS1.0及以上协议版本，同时支持TLS1.3协议。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt) [ - tls-1-2-strict-no-cbc：支持TLS1.2及以上协议版本，且不含CBC算法的套件。](tag:hws,hws_hk,ocb,tlf,ctc,hcso,ct,sbc,tm,cmcc,dt)  [**取值范围**：](tag:hws_eu,g42,hk_g42,hcso_dt) [ - tls-1-0：支持TLS1.0及以上协议版本和常见加密套件，客户端优先。](tag:hws_eu,g42,hk_g42,hcso_dt) [ - tls-1-1：支持TLS1.1及以上协议版本和常见加密套件，客户端优先。](tag:hws_eu,g42,hk_g42,hcso_dt) [ - tls-1-2：支持TLS1.2及以上协议版本和常见加密套件，客户端优先。](tag:hws_eu,g42,hk_g42,hcso_dt) [ - tls-1-2-strict：仅支持TLS1.2及以上协议版本和部分加密套件（不含CBC算法套件），服务器优先。](tag:hws_eu,g42,hk_g42,hcso_dt)  **默认取值**： tls-1-2  [不支持tls1.3协议的套件。](tag:tm,hws_eu,g42,hk_g42)

        :param tls_ciphers_policy: The tls_ciphers_policy of this UpdateListenerOption.
        :type tls_ciphers_policy: str
        """
        self._tls_ciphers_policy = tls_ciphers_policy

    @property
    def security_policy_id(self):
        r"""Gets the security_policy_id of this UpdateListenerOption.

        **参数解释**： 自定义安全策略的ID。获取方式请参见[查询自定义安全策略列表](ListSecurityPolicies.xml)。  [**约束限制**： - 仅对HTTPS协议类型的监听器且关联LB为独享型时有效。 - 若同时设置了security_policy_id和tls_ciphers_policy，则仅security_policy_id生效。 - 加密套件的优先顺序为ecc套件、rsa套件、tls1.3协议的套件（既支持ecc又支持rsa） ](tag:hws,hws_hk,hws_eu,ocb,ctc,hcso,g42,tm,cmcc,hk_g42,dt)  [**约束限制**： - 仅对HTTPS协议类型的监听器有效](tag:hcso_dt)  **取值范围**： 不涉及  **默认取值**： 不涉及  [不支持tls1.3协议的套件。](tag:hws_eu,g42,hk_g42)

        :return: The security_policy_id of this UpdateListenerOption.
        :rtype: str
        """
        return self._security_policy_id

    @security_policy_id.setter
    def security_policy_id(self, security_policy_id):
        r"""Sets the security_policy_id of this UpdateListenerOption.

        **参数解释**： 自定义安全策略的ID。获取方式请参见[查询自定义安全策略列表](ListSecurityPolicies.xml)。  [**约束限制**： - 仅对HTTPS协议类型的监听器且关联LB为独享型时有效。 - 若同时设置了security_policy_id和tls_ciphers_policy，则仅security_policy_id生效。 - 加密套件的优先顺序为ecc套件、rsa套件、tls1.3协议的套件（既支持ecc又支持rsa） ](tag:hws,hws_hk,hws_eu,ocb,ctc,hcso,g42,tm,cmcc,hk_g42,dt)  [**约束限制**： - 仅对HTTPS协议类型的监听器有效](tag:hcso_dt)  **取值范围**： 不涉及  **默认取值**： 不涉及  [不支持tls1.3协议的套件。](tag:hws_eu,g42,hk_g42)

        :param security_policy_id: The security_policy_id of this UpdateListenerOption.
        :type security_policy_id: str
        """
        self._security_policy_id = security_policy_id

    @property
    def enable_member_retry(self):
        r"""Gets the enable_member_retry of this UpdateListenerOption.

        **参数解释**： 是否开启后端服务器的重试。  [**约束限制**： - 若关联是共享型LB，仅在protocol为HTTP、TERMINATED_HTTPS时才能传入该字段。 - 若关联是独享型LB，仅在protocol为HTTP、HTTPS和QUIC时才能传入该字段。 ](tag:hws,hws_hk,ocb,ctc,hcs,g42,tm,cmcc,hk_g42,hws_ocb,hk_vdf,srg,fcs,dt)  [**约束限制**： - 仅在protocol为HTTP、HTTPS时才能传入该字段。](tag:hws_eu,hcso_dt)  **取值范围**： true 开启重试；false 不开启重试。  **默认取值**： 不涉及。  [不支持QUIC。](tag:tm,hws_eu,g42,hk_g42,hcso_dt,dt)

        :return: The enable_member_retry of this UpdateListenerOption.
        :rtype: bool
        """
        return self._enable_member_retry

    @enable_member_retry.setter
    def enable_member_retry(self, enable_member_retry):
        r"""Sets the enable_member_retry of this UpdateListenerOption.

        **参数解释**： 是否开启后端服务器的重试。  [**约束限制**： - 若关联是共享型LB，仅在protocol为HTTP、TERMINATED_HTTPS时才能传入该字段。 - 若关联是独享型LB，仅在protocol为HTTP、HTTPS和QUIC时才能传入该字段。 ](tag:hws,hws_hk,ocb,ctc,hcs,g42,tm,cmcc,hk_g42,hws_ocb,hk_vdf,srg,fcs,dt)  [**约束限制**： - 仅在protocol为HTTP、HTTPS时才能传入该字段。](tag:hws_eu,hcso_dt)  **取值范围**： true 开启重试；false 不开启重试。  **默认取值**： 不涉及。  [不支持QUIC。](tag:tm,hws_eu,g42,hk_g42,hcso_dt,dt)

        :param enable_member_retry: The enable_member_retry of this UpdateListenerOption.
        :type enable_member_retry: bool
        """
        self._enable_member_retry = enable_member_retry

    @property
    def member_timeout(self):
        r"""Gets the member_timeout of this UpdateListenerOption.

        **参数解释**： 等待后端服务器响应超时时间，单位：秒。请求转发后端服务器后，在等待超时member_timeout时长没有响应，负载均衡将终止等待，并返回HTTP504错误码。  **约束限制**： 仅支持协议为HTTP/HTTPS的监听器。  **取值范围**： 1-300s。  **默认取值**： 不涉及

        :return: The member_timeout of this UpdateListenerOption.
        :rtype: int
        """
        return self._member_timeout

    @member_timeout.setter
    def member_timeout(self, member_timeout):
        r"""Sets the member_timeout of this UpdateListenerOption.

        **参数解释**： 等待后端服务器响应超时时间，单位：秒。请求转发后端服务器后，在等待超时member_timeout时长没有响应，负载均衡将终止等待，并返回HTTP504错误码。  **约束限制**： 仅支持协议为HTTP/HTTPS的监听器。  **取值范围**： 1-300s。  **默认取值**： 不涉及

        :param member_timeout: The member_timeout of this UpdateListenerOption.
        :type member_timeout: int
        """
        self._member_timeout = member_timeout

    @property
    def client_timeout(self):
        r"""Gets the client_timeout of this UpdateListenerOption.

        **参数解释**： 等待客户端请求超时时间，单位：秒。仅限协议为HTTP、HTTPS的监听器配置。  **约束限制**： TCP，UDP协议的监听器不支持此字段。  **取值范围**： 1-300s  **默认取值**： 不涉及

        :return: The client_timeout of this UpdateListenerOption.
        :rtype: int
        """
        return self._client_timeout

    @client_timeout.setter
    def client_timeout(self, client_timeout):
        r"""Sets the client_timeout of this UpdateListenerOption.

        **参数解释**： 等待客户端请求超时时间，单位：秒。仅限协议为HTTP、HTTPS的监听器配置。  **约束限制**： TCP，UDP协议的监听器不支持此字段。  **取值范围**： 1-300s  **默认取值**： 不涉及

        :param client_timeout: The client_timeout of this UpdateListenerOption.
        :type client_timeout: int
        """
        self._client_timeout = client_timeout

    @property
    def keepalive_timeout(self):
        r"""Gets the keepalive_timeout of this UpdateListenerOption.

        **参数解释**： 客户端连接空闲超时时间，单位：秒。在超过keepalive_timeout时长一直没有请求，负载均衡会暂时中断当前连接，直到下一次请求时重新建立新的连接。  **约束限制**： 共享型实例的UDP监听器不支持此字段。  **取值范围**： - TCP、UDP和IP监听器：10-4000s。 - HTTP、HTTPS和TERMINATED_HTTPS监听器：0-4000s。  **默认取值**： 不涉及

        :return: The keepalive_timeout of this UpdateListenerOption.
        :rtype: int
        """
        return self._keepalive_timeout

    @keepalive_timeout.setter
    def keepalive_timeout(self, keepalive_timeout):
        r"""Sets the keepalive_timeout of this UpdateListenerOption.

        **参数解释**： 客户端连接空闲超时时间，单位：秒。在超过keepalive_timeout时长一直没有请求，负载均衡会暂时中断当前连接，直到下一次请求时重新建立新的连接。  **约束限制**： 共享型实例的UDP监听器不支持此字段。  **取值范围**： - TCP、UDP和IP监听器：10-4000s。 - HTTP、HTTPS和TERMINATED_HTTPS监听器：0-4000s。  **默认取值**： 不涉及

        :param keepalive_timeout: The keepalive_timeout of this UpdateListenerOption.
        :type keepalive_timeout: int
        """
        self._keepalive_timeout = keepalive_timeout

    @property
    def ipgroup(self):
        r"""Gets the ipgroup of this UpdateListenerOption.

        :return: The ipgroup of this UpdateListenerOption.
        :rtype: :class:`huaweicloudsdkelb.v3.UpdateListenerIpGroupOption`
        """
        return self._ipgroup

    @ipgroup.setter
    def ipgroup(self, ipgroup):
        r"""Sets the ipgroup of this UpdateListenerOption.

        :param ipgroup: The ipgroup of this UpdateListenerOption.
        :type ipgroup: :class:`huaweicloudsdkelb.v3.UpdateListenerIpGroupOption`
        """
        self._ipgroup = ipgroup

    @property
    def transparent_client_ip_enable(self):
        r"""Gets the transparent_client_ip_enable of this UpdateListenerOption.

        **参数解释**： 是否透传客户端IP地址。开启后客户端IP地址将透传到后端服务器。 [仅作用于共享型LB的TCP/UDP监听器。  **约束限制**： - 开启特性后，ELB和后端服务器之间直接使用真实的IP访问。 - 开启特性后，不支持同一台服务器既作为后端服务器又作为客户端的场景。 - 开启特性后，不支持变更后端服务器规格。 ](tag:hws,hws_hk,ocb,ctc,hcs,g42,tm,cmcc,hk_g42,hws_ocb,hk_vdf,srg,fcs,dt)  **取值范围**： - 共享型LB的TCP/UDP监听器可设置为true或false，不传默认为false。 - 共享型LB的HTTP/HTTPS监听器只支持设置为true，不传默认为true。 - 独享型负载均衡器所有协议的监听器只支持设置为true，不传默认为true。  **默认取值**： 不涉及  [只设支持置为true，不传默认为true。](tag:hws_eu,hcso_dt)

        :return: The transparent_client_ip_enable of this UpdateListenerOption.
        :rtype: bool
        """
        return self._transparent_client_ip_enable

    @transparent_client_ip_enable.setter
    def transparent_client_ip_enable(self, transparent_client_ip_enable):
        r"""Sets the transparent_client_ip_enable of this UpdateListenerOption.

        **参数解释**： 是否透传客户端IP地址。开启后客户端IP地址将透传到后端服务器。 [仅作用于共享型LB的TCP/UDP监听器。  **约束限制**： - 开启特性后，ELB和后端服务器之间直接使用真实的IP访问。 - 开启特性后，不支持同一台服务器既作为后端服务器又作为客户端的场景。 - 开启特性后，不支持变更后端服务器规格。 ](tag:hws,hws_hk,ocb,ctc,hcs,g42,tm,cmcc,hk_g42,hws_ocb,hk_vdf,srg,fcs,dt)  **取值范围**： - 共享型LB的TCP/UDP监听器可设置为true或false，不传默认为false。 - 共享型LB的HTTP/HTTPS监听器只支持设置为true，不传默认为true。 - 独享型负载均衡器所有协议的监听器只支持设置为true，不传默认为true。  **默认取值**： 不涉及  [只设支持置为true，不传默认为true。](tag:hws_eu,hcso_dt)

        :param transparent_client_ip_enable: The transparent_client_ip_enable of this UpdateListenerOption.
        :type transparent_client_ip_enable: bool
        """
        self._transparent_client_ip_enable = transparent_client_ip_enable

    @property
    def proxy_protocol_enable(self):
        r"""Gets the proxy_protocol_enable of this UpdateListenerOption.

        **参数解释**： 是否开启proxy_protocol。 **约束限制**： 仅TLS和TCP协议监听器可指定，其他协议的监听器该字段不生效，proxy_protocol不开启。 **取值范围**： true 开启，false 不开启。 **默认取值**： false

        :return: The proxy_protocol_enable of this UpdateListenerOption.
        :rtype: bool
        """
        return self._proxy_protocol_enable

    @proxy_protocol_enable.setter
    def proxy_protocol_enable(self, proxy_protocol_enable):
        r"""Sets the proxy_protocol_enable of this UpdateListenerOption.

        **参数解释**： 是否开启proxy_protocol。 **约束限制**： 仅TLS和TCP协议监听器可指定，其他协议的监听器该字段不生效，proxy_protocol不开启。 **取值范围**： true 开启，false 不开启。 **默认取值**： false

        :param proxy_protocol_enable: The proxy_protocol_enable of this UpdateListenerOption.
        :type proxy_protocol_enable: bool
        """
        self._proxy_protocol_enable = proxy_protocol_enable

    @property
    def enhance_l7policy_enable(self):
        r"""Gets the enhance_l7policy_enable of this UpdateListenerOption.

        **参数解释**： 是否开启高级转发策略功能。开启高级转发策略后，支持更灵活的转发策略和转发规则设置。 开启后支持如下场景： - 转发策略的action字段支持指定为REDIRECT_TO_URL,FIXED_RESPONSE，即支持URL重定向和响应固定的内容给客户端。 - 转发策略支持指定priority、redirect_url_config、fixed_response_config字段。 - 转发规则rule的type可以指定METHOD, HEADER, QUERY_STRING, SOURCE_IP这几种取值。 - 转发规则rule的type为HOST_NAME时，转发规则rule的value支持通配符*。 - 转发规则支持指定conditions字段。  **约束限制**： - 开启后不支持关闭。 - 开启高级转发策略后，监听器关联的转发策略的匹配优先级由转发策略的priority字段来决定，不再自动排序。具体说明详见转发策略的priority字段的说明。  **取值范围**： true开启，false不开启。  **默认取值**： false  [荷兰region不支持该字段，请勿使用。](tag:dt)

        :return: The enhance_l7policy_enable of this UpdateListenerOption.
        :rtype: bool
        """
        return self._enhance_l7policy_enable

    @enhance_l7policy_enable.setter
    def enhance_l7policy_enable(self, enhance_l7policy_enable):
        r"""Sets the enhance_l7policy_enable of this UpdateListenerOption.

        **参数解释**： 是否开启高级转发策略功能。开启高级转发策略后，支持更灵活的转发策略和转发规则设置。 开启后支持如下场景： - 转发策略的action字段支持指定为REDIRECT_TO_URL,FIXED_RESPONSE，即支持URL重定向和响应固定的内容给客户端。 - 转发策略支持指定priority、redirect_url_config、fixed_response_config字段。 - 转发规则rule的type可以指定METHOD, HEADER, QUERY_STRING, SOURCE_IP这几种取值。 - 转发规则rule的type为HOST_NAME时，转发规则rule的value支持通配符*。 - 转发规则支持指定conditions字段。  **约束限制**： - 开启后不支持关闭。 - 开启高级转发策略后，监听器关联的转发策略的匹配优先级由转发策略的priority字段来决定，不再自动排序。具体说明详见转发策略的priority字段的说明。  **取值范围**： true开启，false不开启。  **默认取值**： false  [荷兰region不支持该字段，请勿使用。](tag:dt)

        :param enhance_l7policy_enable: The enhance_l7policy_enable of this UpdateListenerOption.
        :type enhance_l7policy_enable: bool
        """
        self._enhance_l7policy_enable = enhance_l7policy_enable

    @property
    def quic_config(self):
        r"""Gets the quic_config of this UpdateListenerOption.

        :return: The quic_config of this UpdateListenerOption.
        :rtype: :class:`huaweicloudsdkelb.v3.UpdateListenerQuicConfigOption`
        """
        return self._quic_config

    @quic_config.setter
    def quic_config(self, quic_config):
        r"""Sets the quic_config of this UpdateListenerOption.

        :param quic_config: The quic_config of this UpdateListenerOption.
        :type quic_config: :class:`huaweicloudsdkelb.v3.UpdateListenerQuicConfigOption`
        """
        self._quic_config = quic_config

    @property
    def protection_status(self):
        r"""Gets the protection_status of this UpdateListenerOption.

        **参数解释**： 修改保护状态。  **约束限制**： 不涉及  **取值范围**： - nonProtection: 不保护 - consoleProtection: 控制台修改保护  **默认取值**： 不涉及

        :return: The protection_status of this UpdateListenerOption.
        :rtype: str
        """
        return self._protection_status

    @protection_status.setter
    def protection_status(self, protection_status):
        r"""Sets the protection_status of this UpdateListenerOption.

        **参数解释**： 修改保护状态。  **约束限制**： 不涉及  **取值范围**： - nonProtection: 不保护 - consoleProtection: 控制台修改保护  **默认取值**： 不涉及

        :param protection_status: The protection_status of this UpdateListenerOption.
        :type protection_status: str
        """
        self._protection_status = protection_status

    @property
    def protection_reason(self):
        r"""Gets the protection_reason of this UpdateListenerOption.

        **参数解释**： 设置保护的原因。作为protection_status的状态设置的原因。  **约束限制**： 仅当protection_status为consoleProtection时有效。  **取值范围**： 除'<'和'>'外通用Unicode字符集字符，最大255个字符。  **默认取值**： 不涉及

        :return: The protection_reason of this UpdateListenerOption.
        :rtype: str
        """
        return self._protection_reason

    @protection_reason.setter
    def protection_reason(self, protection_reason):
        r"""Sets the protection_reason of this UpdateListenerOption.

        **参数解释**： 设置保护的原因。作为protection_status的状态设置的原因。  **约束限制**： 仅当protection_status为consoleProtection时有效。  **取值范围**： 除'<'和'>'外通用Unicode字符集字符，最大255个字符。  **默认取值**： 不涉及

        :param protection_reason: The protection_reason of this UpdateListenerOption.
        :type protection_reason: str
        """
        self._protection_reason = protection_reason

    @property
    def gzip_enable(self):
        r"""Gets the gzip_enable of this UpdateListenerOption.

        **参数解释**： ELB是否开启gzip压缩。  [**约束限制**：仅HTTP/HTTPS类型监听器支持配置。](tag:tm,hws_eu,g42,hk_g42,hcso_dt,dt) [**约束限制**：仅HTTP/HTTPS/QUIC类型监听器支持配置。](tag:hws,hws_hk,hws_test,hcs,hcs_sm,hcso,hk_vdf,srg,fcs,fcs_vm,mix,ocb,ctc,cmcc,ct,sbc,hws_ocb,hk_sbc)  **取值范围**： 不涉及  **默认取值**： false

        :return: The gzip_enable of this UpdateListenerOption.
        :rtype: bool
        """
        return self._gzip_enable

    @gzip_enable.setter
    def gzip_enable(self, gzip_enable):
        r"""Sets the gzip_enable of this UpdateListenerOption.

        **参数解释**： ELB是否开启gzip压缩。  [**约束限制**：仅HTTP/HTTPS类型监听器支持配置。](tag:tm,hws_eu,g42,hk_g42,hcso_dt,dt) [**约束限制**：仅HTTP/HTTPS/QUIC类型监听器支持配置。](tag:hws,hws_hk,hws_test,hcs,hcs_sm,hcso,hk_vdf,srg,fcs,fcs_vm,mix,ocb,ctc,cmcc,ct,sbc,hws_ocb,hk_sbc)  **取值范围**： 不涉及  **默认取值**： false

        :param gzip_enable: The gzip_enable of this UpdateListenerOption.
        :type gzip_enable: bool
        """
        self._gzip_enable = gzip_enable

    @property
    def ssl_early_data_enable(self):
        r"""Gets the ssl_early_data_enable of this UpdateListenerOption.

        **参数解释**： 监听器0-RTT能力开关。  **约束限制**： 仅HTTPS类型监听器支持配置，需要依赖TLSv1.3安全策略协议。开启 ssl_early_data 后，有重放攻击的风险，请谨慎开启。  **取值范围**： - true：开启监听器0-RTT能力。 - false：关闭监听器0-RTT能力。  **默认取值**： false

        :return: The ssl_early_data_enable of this UpdateListenerOption.
        :rtype: bool
        """
        return self._ssl_early_data_enable

    @ssl_early_data_enable.setter
    def ssl_early_data_enable(self, ssl_early_data_enable):
        r"""Sets the ssl_early_data_enable of this UpdateListenerOption.

        **参数解释**： 监听器0-RTT能力开关。  **约束限制**： 仅HTTPS类型监听器支持配置，需要依赖TLSv1.3安全策略协议。开启 ssl_early_data 后，有重放攻击的风险，请谨慎开启。  **取值范围**： - true：开启监听器0-RTT能力。 - false：关闭监听器0-RTT能力。  **默认取值**： false

        :param ssl_early_data_enable: The ssl_early_data_enable of this UpdateListenerOption.
        :type ssl_early_data_enable: bool
        """
        self._ssl_early_data_enable = ssl_early_data_enable

    @property
    def cps(self):
        r"""Gets the cps of this UpdateListenerOption.

        **参数解释**： 监听器新建限速，单位：个/秒。  **约束限制**： 当该限速值大于LB的限速值时，以LB的限速值生效。  **取值范围**： 为0-1000000，单位：个/秒。  **默认取值**： 0，表示不限速。

        :return: The cps of this UpdateListenerOption.
        :rtype: int
        """
        return self._cps

    @cps.setter
    def cps(self, cps):
        r"""Sets the cps of this UpdateListenerOption.

        **参数解释**： 监听器新建限速，单位：个/秒。  **约束限制**： 当该限速值大于LB的限速值时，以LB的限速值生效。  **取值范围**： 为0-1000000，单位：个/秒。  **默认取值**： 0，表示不限速。

        :param cps: The cps of this UpdateListenerOption.
        :type cps: int
        """
        self._cps = cps

    @property
    def connection(self):
        r"""Gets the connection of this UpdateListenerOption.

        **参数解释**： 监听器并发限速，单位：个。  **约束限制**： 当该限速值大于LB的限速值时，以LB的限速值生效。  **取值范围**： 为0-1000000，单位：个。  **默认取值**： 0，表示不限速。

        :return: The connection of this UpdateListenerOption.
        :rtype: int
        """
        return self._connection

    @connection.setter
    def connection(self, connection):
        r"""Sets the connection of this UpdateListenerOption.

        **参数解释**： 监听器并发限速，单位：个。  **约束限制**： 当该限速值大于LB的限速值时，以LB的限速值生效。  **取值范围**： 为0-1000000，单位：个。  **默认取值**： 0，表示不限速。

        :param connection: The connection of this UpdateListenerOption.
        :type connection: int
        """
        self._connection = connection

    @property
    def nat64_enable(self):
        r"""Gets the nat64_enable of this UpdateListenerOption.

        **参数解释**： 监听器地址转换能力开关，可以实现客户端通过访问LB的IPv4或者IPv6地址，来访问IPv4后端和IPv6后端。  **约束限制**： 仅对于TCP、UDP协议类型的监听器生效，与transparent_client_ip_enable，获取客户端ip功能开关互斥，开启地址转换同时需要保证获取客户端ip功能关闭。  **取值范围**： - true：开启地址转换功能。 - false：关闭地址转换功能。  **默认取值**： false

        :return: The nat64_enable of this UpdateListenerOption.
        :rtype: bool
        """
        return self._nat64_enable

    @nat64_enable.setter
    def nat64_enable(self, nat64_enable):
        r"""Sets the nat64_enable of this UpdateListenerOption.

        **参数解释**： 监听器地址转换能力开关，可以实现客户端通过访问LB的IPv4或者IPv6地址，来访问IPv4后端和IPv6后端。  **约束限制**： 仅对于TCP、UDP协议类型的监听器生效，与transparent_client_ip_enable，获取客户端ip功能开关互斥，开启地址转换同时需要保证获取客户端ip功能关闭。  **取值范围**： - true：开启地址转换功能。 - false：关闭地址转换功能。  **默认取值**： false

        :param nat64_enable: The nat64_enable of this UpdateListenerOption.
        :type nat64_enable: bool
        """
        self._nat64_enable = nat64_enable

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, UpdateListenerOption):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other

# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateMasterSlavePoolOption:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'description': 'str',
        'lb_algorithm': 'str',
        'loadbalancer_id': 'str',
        'listener_id': 'str',
        'name': 'str',
        'project_id': 'str',
        'protocol': 'str',
        'session_persistence': 'CreatePoolSessionPersistenceOption',
        'vpc_id': 'str',
        'type': 'str',
        'ip_version': 'str',
        'members': 'list[CreateMasterSlaveMemberOption]',
        'healthmonitor': 'CreateMasterSlaveHealthMonitorOption',
        'any_port_enable': 'bool',
        'connection_drain': 'ConnectionDrain',
        'quic_cid_hash_strategy': 'QuicCidHashStrategy',
        'enterprise_project_id': 'str',
        'public_border_group': 'str'
    }

    attribute_map = {
        'description': 'description',
        'lb_algorithm': 'lb_algorithm',
        'loadbalancer_id': 'loadbalancer_id',
        'listener_id': 'listener_id',
        'name': 'name',
        'project_id': 'project_id',
        'protocol': 'protocol',
        'session_persistence': 'session_persistence',
        'vpc_id': 'vpc_id',
        'type': 'type',
        'ip_version': 'ip_version',
        'members': 'members',
        'healthmonitor': 'healthmonitor',
        'any_port_enable': 'any_port_enable',
        'connection_drain': 'connection_drain',
        'quic_cid_hash_strategy': 'quic_cid_hash_strategy',
        'enterprise_project_id': 'enterprise_project_id',
        'public_border_group': 'public_border_group'
    }

    def __init__(self, description=None, lb_algorithm=None, loadbalancer_id=None, listener_id=None, name=None, project_id=None, protocol=None, session_persistence=None, vpc_id=None, type=None, ip_version=None, members=None, healthmonitor=None, any_port_enable=None, connection_drain=None, quic_cid_hash_strategy=None, enterprise_project_id=None, public_border_group=None):
        r"""CreateMasterSlavePoolOption

        The model defined in huaweicloud sdk

        :param description: **参数解释**： 后端服务器组的描述信息。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及
        :type description: str
        :param lb_algorithm: **参数解释**： 后端服务器组的负载均衡算法。  **约束限制**： 不涉及  **取值范围**： - ROUND_ROBIN：加权轮询算法。 - LEAST_CONNECTIONS：加权最少连接算法。 - SOURCE_IP：源IP算法。 - QUIC_CID：连接ID算法。  **默认取值**： 不涉及  [不支持QUIC_CID。](tag:tm,hws_eu,g42,hk_g42,hcso_dt)  [荷兰region不支持QUIC_CID。](tag:dt)
        :type lb_algorithm: str
        :param loadbalancer_id: **参数解释**： 后端服务器组关联的LB的ID。获取方式请参见[查询负载均衡器列表](ListLoadBalancers.xml)。  **约束限制**： listener_id，loadbalancer_id，type至少指定一个。  **取值范围**： 不涉及  **默认取值**： 不涉及
        :type loadbalancer_id: str
        :param listener_id: **参数解释**： 后端服务器组关联的监听器的ID。获取方式请参见[查询监听器列表](ListListeners.xml)。  **约束限制**： listener_id，loadbalancer_id，type至少指定一个。  **取值范围**： 不涉及  **默认取值**： 不涉及
        :type listener_id: str
        :param name: **参数解释**： 后端服务器组的名称。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及
        :type name: str
        :param project_id: **参数解释**： 项目ID。获取方式请参见[获取项目ID](elb_fl_0008.xml)。  **约束限制**： 不涉及  **取值范围**： 长度为32个字符，由小写字母和数字组成。  **默认取值**： 不涉及  &gt; 该字段实际无效，最终使用url中的project_id。
        :type project_id: str
        :param protocol: **参数解释**： 后端服务器组的后端协议。  **约束限制**： - listener的protocol为UDP时，pool的protocol必须为UDP或QUIC。 - listener的protocol为TCP时，pool的protocol必须为TCP。 - listener的protocol为TLS时，pool的protocol必须为TLS或TCP（且只能使用ip_version为v4的TCP pool）。 - 其他协议监听器不支持主备后端服务器组。  **取值范围**： TCP、UDP、QUIC、TLS。  **默认取值**： 不涉及  [不支持QUIC。](tag:tm,hws_eu,g42,hk_g42,hcso_dt)  [荷兰region不支持QUIC。](tag:dt)
        :type protocol: str
        :param session_persistence: 
        :type session_persistence: :class:`huaweicloudsdkelb.v3.CreatePoolSessionPersistenceOption`
        :param vpc_id: **参数解释**： 后端服务器组关联的虚拟私有云的ID。  **约束限制**： - 只能挂载到该虚拟私有云下。 - 只能添加该虚拟私有云下的后端服务器或跨VPC的后端服务器。 - type必须指定为instance。 - pool的protocol为IP时，必须指定vpc_id，且与LB的vpc_id相同。 - 若未指定vpc_id，则后续添加后端服务器时，vpc_id由后端服务器所在的虚拟私有云确定。  **取值范围**： 不涉及  **默认取值**： 不涉及
        :type vpc_id: str
        :param type: **参数解释**： 后端服务器组的类型。  **约束限制**： 不涉及  **取值范围**： - instance：允许任意类型的后端，type指定为该类型时，vpc_id是必选字段。 - ip：只能添加IP类型后端，type指定为该类型时，vpc_id不允许指定。  **默认取值**： 不涉及
        :type type: str
        :param ip_version: **参数解释**： 后端服务器组支持的IP版本。  **约束限制**： 不涉及  [**取值范围**： - 共享型：固定为v4； - 独享型：取值dualstack、v4。当协议为TCP/UDP时，ip_version为dualstack，表示双栈。当协议为HTTP时，ip_version为v4。 ](tag:hws,hws_hk,ocb,ctc,hcs,g42,tm,cmcc,hk_g42,hws_ocb,hk_vdf,srg,fcs)  [**取值范围**：dualstack、v4。当协议为TCP/UDP时，ip_version为dualstack，表示双栈。当协议为HTTP时，ip_version为v4。](tag:hcso_dt)  **默认取值**： 不涉及  [不支持IPv6，只会返回v4。](tag:dt)
        :type ip_version: str
        :param members: **参数解释**： 主备服务器组的后端服务器。  **约束限制**： 只能添加2个后端服务器，必须有一个为主，一个为备。
        :type members: list[:class:`huaweicloudsdkelb.v3.CreateMasterSlaveMemberOption`]
        :param healthmonitor: 
        :type healthmonitor: :class:`huaweicloudsdkelb.v3.CreateMasterSlaveHealthMonitorOption`
        :param any_port_enable: **参数解释**： 后端是否开启全端口转发。开启后，后端服务器端口与前端监听器端口保持一致。关闭后，请求会转发给后端服务器protocol_port字段指定端口。  **约束限制**： 仅QUIC、TCP、UDP的pool支持。  **取值范围**： - false 不开启 - true：开启  **默认取值**： 不涉及
        :type any_port_enable: bool
        :param connection_drain: 
        :type connection_drain: :class:`huaweicloudsdkelb.v3.ConnectionDrain`
        :param quic_cid_hash_strategy: 
        :type quic_cid_hash_strategy: :class:`huaweicloudsdkelb.v3.QuicCidHashStrategy`
        :param enterprise_project_id: **参数解释**： 资源所属的企业项目ID。通过企业项目管理控制台获取。创建时不传则资源属于default企业项目，返回enterprise_project_id&#x3D;\&quot;0\&quot;。  **约束限制**： 不能传入空字符串\&quot;\&quot;或不存在的企业项目ID。  **取值范围**： 不涉及  **默认取值**： \&quot;0\&quot;  [不支持该字段，请勿使用。](tag:dt,hcso_dt)
        :type enterprise_project_id: str
        :param public_border_group: **参数解释**： 公网边界组。  **约束限制**： 不涉及  **取值范围**： - center：表示中心站点的公网边界组 - 边缘站点名称：表示边缘站点的公网边界组  **默认取值**： 不涉及
        :type public_border_group: str
        """
        
        

        self._description = None
        self._lb_algorithm = None
        self._loadbalancer_id = None
        self._listener_id = None
        self._name = None
        self._project_id = None
        self._protocol = None
        self._session_persistence = None
        self._vpc_id = None
        self._type = None
        self._ip_version = None
        self._members = None
        self._healthmonitor = None
        self._any_port_enable = None
        self._connection_drain = None
        self._quic_cid_hash_strategy = None
        self._enterprise_project_id = None
        self._public_border_group = None
        self.discriminator = None

        if description is not None:
            self.description = description
        self.lb_algorithm = lb_algorithm
        if loadbalancer_id is not None:
            self.loadbalancer_id = loadbalancer_id
        if listener_id is not None:
            self.listener_id = listener_id
        if name is not None:
            self.name = name
        if project_id is not None:
            self.project_id = project_id
        self.protocol = protocol
        if session_persistence is not None:
            self.session_persistence = session_persistence
        if vpc_id is not None:
            self.vpc_id = vpc_id
        self.type = type
        if ip_version is not None:
            self.ip_version = ip_version
        self.members = members
        self.healthmonitor = healthmonitor
        if any_port_enable is not None:
            self.any_port_enable = any_port_enable
        if connection_drain is not None:
            self.connection_drain = connection_drain
        if quic_cid_hash_strategy is not None:
            self.quic_cid_hash_strategy = quic_cid_hash_strategy
        if enterprise_project_id is not None:
            self.enterprise_project_id = enterprise_project_id
        if public_border_group is not None:
            self.public_border_group = public_border_group

    @property
    def description(self):
        r"""Gets the description of this CreateMasterSlavePoolOption.

        **参数解释**： 后端服务器组的描述信息。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及

        :return: The description of this CreateMasterSlavePoolOption.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this CreateMasterSlavePoolOption.

        **参数解释**： 后端服务器组的描述信息。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及

        :param description: The description of this CreateMasterSlavePoolOption.
        :type description: str
        """
        self._description = description

    @property
    def lb_algorithm(self):
        r"""Gets the lb_algorithm of this CreateMasterSlavePoolOption.

        **参数解释**： 后端服务器组的负载均衡算法。  **约束限制**： 不涉及  **取值范围**： - ROUND_ROBIN：加权轮询算法。 - LEAST_CONNECTIONS：加权最少连接算法。 - SOURCE_IP：源IP算法。 - QUIC_CID：连接ID算法。  **默认取值**： 不涉及  [不支持QUIC_CID。](tag:tm,hws_eu,g42,hk_g42,hcso_dt)  [荷兰region不支持QUIC_CID。](tag:dt)

        :return: The lb_algorithm of this CreateMasterSlavePoolOption.
        :rtype: str
        """
        return self._lb_algorithm

    @lb_algorithm.setter
    def lb_algorithm(self, lb_algorithm):
        r"""Sets the lb_algorithm of this CreateMasterSlavePoolOption.

        **参数解释**： 后端服务器组的负载均衡算法。  **约束限制**： 不涉及  **取值范围**： - ROUND_ROBIN：加权轮询算法。 - LEAST_CONNECTIONS：加权最少连接算法。 - SOURCE_IP：源IP算法。 - QUIC_CID：连接ID算法。  **默认取值**： 不涉及  [不支持QUIC_CID。](tag:tm,hws_eu,g42,hk_g42,hcso_dt)  [荷兰region不支持QUIC_CID。](tag:dt)

        :param lb_algorithm: The lb_algorithm of this CreateMasterSlavePoolOption.
        :type lb_algorithm: str
        """
        self._lb_algorithm = lb_algorithm

    @property
    def loadbalancer_id(self):
        r"""Gets the loadbalancer_id of this CreateMasterSlavePoolOption.

        **参数解释**： 后端服务器组关联的LB的ID。获取方式请参见[查询负载均衡器列表](ListLoadBalancers.xml)。  **约束限制**： listener_id，loadbalancer_id，type至少指定一个。  **取值范围**： 不涉及  **默认取值**： 不涉及

        :return: The loadbalancer_id of this CreateMasterSlavePoolOption.
        :rtype: str
        """
        return self._loadbalancer_id

    @loadbalancer_id.setter
    def loadbalancer_id(self, loadbalancer_id):
        r"""Sets the loadbalancer_id of this CreateMasterSlavePoolOption.

        **参数解释**： 后端服务器组关联的LB的ID。获取方式请参见[查询负载均衡器列表](ListLoadBalancers.xml)。  **约束限制**： listener_id，loadbalancer_id，type至少指定一个。  **取值范围**： 不涉及  **默认取值**： 不涉及

        :param loadbalancer_id: The loadbalancer_id of this CreateMasterSlavePoolOption.
        :type loadbalancer_id: str
        """
        self._loadbalancer_id = loadbalancer_id

    @property
    def listener_id(self):
        r"""Gets the listener_id of this CreateMasterSlavePoolOption.

        **参数解释**： 后端服务器组关联的监听器的ID。获取方式请参见[查询监听器列表](ListListeners.xml)。  **约束限制**： listener_id，loadbalancer_id，type至少指定一个。  **取值范围**： 不涉及  **默认取值**： 不涉及

        :return: The listener_id of this CreateMasterSlavePoolOption.
        :rtype: str
        """
        return self._listener_id

    @listener_id.setter
    def listener_id(self, listener_id):
        r"""Sets the listener_id of this CreateMasterSlavePoolOption.

        **参数解释**： 后端服务器组关联的监听器的ID。获取方式请参见[查询监听器列表](ListListeners.xml)。  **约束限制**： listener_id，loadbalancer_id，type至少指定一个。  **取值范围**： 不涉及  **默认取值**： 不涉及

        :param listener_id: The listener_id of this CreateMasterSlavePoolOption.
        :type listener_id: str
        """
        self._listener_id = listener_id

    @property
    def name(self):
        r"""Gets the name of this CreateMasterSlavePoolOption.

        **参数解释**： 后端服务器组的名称。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及

        :return: The name of this CreateMasterSlavePoolOption.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this CreateMasterSlavePoolOption.

        **参数解释**： 后端服务器组的名称。  **约束限制**： 不涉及  **取值范围**： 不涉及  **默认取值**： 不涉及

        :param name: The name of this CreateMasterSlavePoolOption.
        :type name: str
        """
        self._name = name

    @property
    def project_id(self):
        r"""Gets the project_id of this CreateMasterSlavePoolOption.

        **参数解释**： 项目ID。获取方式请参见[获取项目ID](elb_fl_0008.xml)。  **约束限制**： 不涉及  **取值范围**： 长度为32个字符，由小写字母和数字组成。  **默认取值**： 不涉及  > 该字段实际无效，最终使用url中的project_id。

        :return: The project_id of this CreateMasterSlavePoolOption.
        :rtype: str
        """
        return self._project_id

    @project_id.setter
    def project_id(self, project_id):
        r"""Sets the project_id of this CreateMasterSlavePoolOption.

        **参数解释**： 项目ID。获取方式请参见[获取项目ID](elb_fl_0008.xml)。  **约束限制**： 不涉及  **取值范围**： 长度为32个字符，由小写字母和数字组成。  **默认取值**： 不涉及  > 该字段实际无效，最终使用url中的project_id。

        :param project_id: The project_id of this CreateMasterSlavePoolOption.
        :type project_id: str
        """
        self._project_id = project_id

    @property
    def protocol(self):
        r"""Gets the protocol of this CreateMasterSlavePoolOption.

        **参数解释**： 后端服务器组的后端协议。  **约束限制**： - listener的protocol为UDP时，pool的protocol必须为UDP或QUIC。 - listener的protocol为TCP时，pool的protocol必须为TCP。 - listener的protocol为TLS时，pool的protocol必须为TLS或TCP（且只能使用ip_version为v4的TCP pool）。 - 其他协议监听器不支持主备后端服务器组。  **取值范围**： TCP、UDP、QUIC、TLS。  **默认取值**： 不涉及  [不支持QUIC。](tag:tm,hws_eu,g42,hk_g42,hcso_dt)  [荷兰region不支持QUIC。](tag:dt)

        :return: The protocol of this CreateMasterSlavePoolOption.
        :rtype: str
        """
        return self._protocol

    @protocol.setter
    def protocol(self, protocol):
        r"""Sets the protocol of this CreateMasterSlavePoolOption.

        **参数解释**： 后端服务器组的后端协议。  **约束限制**： - listener的protocol为UDP时，pool的protocol必须为UDP或QUIC。 - listener的protocol为TCP时，pool的protocol必须为TCP。 - listener的protocol为TLS时，pool的protocol必须为TLS或TCP（且只能使用ip_version为v4的TCP pool）。 - 其他协议监听器不支持主备后端服务器组。  **取值范围**： TCP、UDP、QUIC、TLS。  **默认取值**： 不涉及  [不支持QUIC。](tag:tm,hws_eu,g42,hk_g42,hcso_dt)  [荷兰region不支持QUIC。](tag:dt)

        :param protocol: The protocol of this CreateMasterSlavePoolOption.
        :type protocol: str
        """
        self._protocol = protocol

    @property
    def session_persistence(self):
        r"""Gets the session_persistence of this CreateMasterSlavePoolOption.

        :return: The session_persistence of this CreateMasterSlavePoolOption.
        :rtype: :class:`huaweicloudsdkelb.v3.CreatePoolSessionPersistenceOption`
        """
        return self._session_persistence

    @session_persistence.setter
    def session_persistence(self, session_persistence):
        r"""Sets the session_persistence of this CreateMasterSlavePoolOption.

        :param session_persistence: The session_persistence of this CreateMasterSlavePoolOption.
        :type session_persistence: :class:`huaweicloudsdkelb.v3.CreatePoolSessionPersistenceOption`
        """
        self._session_persistence = session_persistence

    @property
    def vpc_id(self):
        r"""Gets the vpc_id of this CreateMasterSlavePoolOption.

        **参数解释**： 后端服务器组关联的虚拟私有云的ID。  **约束限制**： - 只能挂载到该虚拟私有云下。 - 只能添加该虚拟私有云下的后端服务器或跨VPC的后端服务器。 - type必须指定为instance。 - pool的protocol为IP时，必须指定vpc_id，且与LB的vpc_id相同。 - 若未指定vpc_id，则后续添加后端服务器时，vpc_id由后端服务器所在的虚拟私有云确定。  **取值范围**： 不涉及  **默认取值**： 不涉及

        :return: The vpc_id of this CreateMasterSlavePoolOption.
        :rtype: str
        """
        return self._vpc_id

    @vpc_id.setter
    def vpc_id(self, vpc_id):
        r"""Sets the vpc_id of this CreateMasterSlavePoolOption.

        **参数解释**： 后端服务器组关联的虚拟私有云的ID。  **约束限制**： - 只能挂载到该虚拟私有云下。 - 只能添加该虚拟私有云下的后端服务器或跨VPC的后端服务器。 - type必须指定为instance。 - pool的protocol为IP时，必须指定vpc_id，且与LB的vpc_id相同。 - 若未指定vpc_id，则后续添加后端服务器时，vpc_id由后端服务器所在的虚拟私有云确定。  **取值范围**： 不涉及  **默认取值**： 不涉及

        :param vpc_id: The vpc_id of this CreateMasterSlavePoolOption.
        :type vpc_id: str
        """
        self._vpc_id = vpc_id

    @property
    def type(self):
        r"""Gets the type of this CreateMasterSlavePoolOption.

        **参数解释**： 后端服务器组的类型。  **约束限制**： 不涉及  **取值范围**： - instance：允许任意类型的后端，type指定为该类型时，vpc_id是必选字段。 - ip：只能添加IP类型后端，type指定为该类型时，vpc_id不允许指定。  **默认取值**： 不涉及

        :return: The type of this CreateMasterSlavePoolOption.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this CreateMasterSlavePoolOption.

        **参数解释**： 后端服务器组的类型。  **约束限制**： 不涉及  **取值范围**： - instance：允许任意类型的后端，type指定为该类型时，vpc_id是必选字段。 - ip：只能添加IP类型后端，type指定为该类型时，vpc_id不允许指定。  **默认取值**： 不涉及

        :param type: The type of this CreateMasterSlavePoolOption.
        :type type: str
        """
        self._type = type

    @property
    def ip_version(self):
        r"""Gets the ip_version of this CreateMasterSlavePoolOption.

        **参数解释**： 后端服务器组支持的IP版本。  **约束限制**： 不涉及  [**取值范围**： - 共享型：固定为v4； - 独享型：取值dualstack、v4。当协议为TCP/UDP时，ip_version为dualstack，表示双栈。当协议为HTTP时，ip_version为v4。 ](tag:hws,hws_hk,ocb,ctc,hcs,g42,tm,cmcc,hk_g42,hws_ocb,hk_vdf,srg,fcs)  [**取值范围**：dualstack、v4。当协议为TCP/UDP时，ip_version为dualstack，表示双栈。当协议为HTTP时，ip_version为v4。](tag:hcso_dt)  **默认取值**： 不涉及  [不支持IPv6，只会返回v4。](tag:dt)

        :return: The ip_version of this CreateMasterSlavePoolOption.
        :rtype: str
        """
        return self._ip_version

    @ip_version.setter
    def ip_version(self, ip_version):
        r"""Sets the ip_version of this CreateMasterSlavePoolOption.

        **参数解释**： 后端服务器组支持的IP版本。  **约束限制**： 不涉及  [**取值范围**： - 共享型：固定为v4； - 独享型：取值dualstack、v4。当协议为TCP/UDP时，ip_version为dualstack，表示双栈。当协议为HTTP时，ip_version为v4。 ](tag:hws,hws_hk,ocb,ctc,hcs,g42,tm,cmcc,hk_g42,hws_ocb,hk_vdf,srg,fcs)  [**取值范围**：dualstack、v4。当协议为TCP/UDP时，ip_version为dualstack，表示双栈。当协议为HTTP时，ip_version为v4。](tag:hcso_dt)  **默认取值**： 不涉及  [不支持IPv6，只会返回v4。](tag:dt)

        :param ip_version: The ip_version of this CreateMasterSlavePoolOption.
        :type ip_version: str
        """
        self._ip_version = ip_version

    @property
    def members(self):
        r"""Gets the members of this CreateMasterSlavePoolOption.

        **参数解释**： 主备服务器组的后端服务器。  **约束限制**： 只能添加2个后端服务器，必须有一个为主，一个为备。

        :return: The members of this CreateMasterSlavePoolOption.
        :rtype: list[:class:`huaweicloudsdkelb.v3.CreateMasterSlaveMemberOption`]
        """
        return self._members

    @members.setter
    def members(self, members):
        r"""Sets the members of this CreateMasterSlavePoolOption.

        **参数解释**： 主备服务器组的后端服务器。  **约束限制**： 只能添加2个后端服务器，必须有一个为主，一个为备。

        :param members: The members of this CreateMasterSlavePoolOption.
        :type members: list[:class:`huaweicloudsdkelb.v3.CreateMasterSlaveMemberOption`]
        """
        self._members = members

    @property
    def healthmonitor(self):
        r"""Gets the healthmonitor of this CreateMasterSlavePoolOption.

        :return: The healthmonitor of this CreateMasterSlavePoolOption.
        :rtype: :class:`huaweicloudsdkelb.v3.CreateMasterSlaveHealthMonitorOption`
        """
        return self._healthmonitor

    @healthmonitor.setter
    def healthmonitor(self, healthmonitor):
        r"""Sets the healthmonitor of this CreateMasterSlavePoolOption.

        :param healthmonitor: The healthmonitor of this CreateMasterSlavePoolOption.
        :type healthmonitor: :class:`huaweicloudsdkelb.v3.CreateMasterSlaveHealthMonitorOption`
        """
        self._healthmonitor = healthmonitor

    @property
    def any_port_enable(self):
        r"""Gets the any_port_enable of this CreateMasterSlavePoolOption.

        **参数解释**： 后端是否开启全端口转发。开启后，后端服务器端口与前端监听器端口保持一致。关闭后，请求会转发给后端服务器protocol_port字段指定端口。  **约束限制**： 仅QUIC、TCP、UDP的pool支持。  **取值范围**： - false 不开启 - true：开启  **默认取值**： 不涉及

        :return: The any_port_enable of this CreateMasterSlavePoolOption.
        :rtype: bool
        """
        return self._any_port_enable

    @any_port_enable.setter
    def any_port_enable(self, any_port_enable):
        r"""Sets the any_port_enable of this CreateMasterSlavePoolOption.

        **参数解释**： 后端是否开启全端口转发。开启后，后端服务器端口与前端监听器端口保持一致。关闭后，请求会转发给后端服务器protocol_port字段指定端口。  **约束限制**： 仅QUIC、TCP、UDP的pool支持。  **取值范围**： - false 不开启 - true：开启  **默认取值**： 不涉及

        :param any_port_enable: The any_port_enable of this CreateMasterSlavePoolOption.
        :type any_port_enable: bool
        """
        self._any_port_enable = any_port_enable

    @property
    def connection_drain(self):
        r"""Gets the connection_drain of this CreateMasterSlavePoolOption.

        :return: The connection_drain of this CreateMasterSlavePoolOption.
        :rtype: :class:`huaweicloudsdkelb.v3.ConnectionDrain`
        """
        return self._connection_drain

    @connection_drain.setter
    def connection_drain(self, connection_drain):
        r"""Sets the connection_drain of this CreateMasterSlavePoolOption.

        :param connection_drain: The connection_drain of this CreateMasterSlavePoolOption.
        :type connection_drain: :class:`huaweicloudsdkelb.v3.ConnectionDrain`
        """
        self._connection_drain = connection_drain

    @property
    def quic_cid_hash_strategy(self):
        r"""Gets the quic_cid_hash_strategy of this CreateMasterSlavePoolOption.

        :return: The quic_cid_hash_strategy of this CreateMasterSlavePoolOption.
        :rtype: :class:`huaweicloudsdkelb.v3.QuicCidHashStrategy`
        """
        return self._quic_cid_hash_strategy

    @quic_cid_hash_strategy.setter
    def quic_cid_hash_strategy(self, quic_cid_hash_strategy):
        r"""Sets the quic_cid_hash_strategy of this CreateMasterSlavePoolOption.

        :param quic_cid_hash_strategy: The quic_cid_hash_strategy of this CreateMasterSlavePoolOption.
        :type quic_cid_hash_strategy: :class:`huaweicloudsdkelb.v3.QuicCidHashStrategy`
        """
        self._quic_cid_hash_strategy = quic_cid_hash_strategy

    @property
    def enterprise_project_id(self):
        r"""Gets the enterprise_project_id of this CreateMasterSlavePoolOption.

        **参数解释**： 资源所属的企业项目ID。通过企业项目管理控制台获取。创建时不传则资源属于default企业项目，返回enterprise_project_id=\"0\"。  **约束限制**： 不能传入空字符串\"\"或不存在的企业项目ID。  **取值范围**： 不涉及  **默认取值**： \"0\"  [不支持该字段，请勿使用。](tag:dt,hcso_dt)

        :return: The enterprise_project_id of this CreateMasterSlavePoolOption.
        :rtype: str
        """
        return self._enterprise_project_id

    @enterprise_project_id.setter
    def enterprise_project_id(self, enterprise_project_id):
        r"""Sets the enterprise_project_id of this CreateMasterSlavePoolOption.

        **参数解释**： 资源所属的企业项目ID。通过企业项目管理控制台获取。创建时不传则资源属于default企业项目，返回enterprise_project_id=\"0\"。  **约束限制**： 不能传入空字符串\"\"或不存在的企业项目ID。  **取值范围**： 不涉及  **默认取值**： \"0\"  [不支持该字段，请勿使用。](tag:dt,hcso_dt)

        :param enterprise_project_id: The enterprise_project_id of this CreateMasterSlavePoolOption.
        :type enterprise_project_id: str
        """
        self._enterprise_project_id = enterprise_project_id

    @property
    def public_border_group(self):
        r"""Gets the public_border_group of this CreateMasterSlavePoolOption.

        **参数解释**： 公网边界组。  **约束限制**： 不涉及  **取值范围**： - center：表示中心站点的公网边界组 - 边缘站点名称：表示边缘站点的公网边界组  **默认取值**： 不涉及

        :return: The public_border_group of this CreateMasterSlavePoolOption.
        :rtype: str
        """
        return self._public_border_group

    @public_border_group.setter
    def public_border_group(self, public_border_group):
        r"""Sets the public_border_group of this CreateMasterSlavePoolOption.

        **参数解释**： 公网边界组。  **约束限制**： 不涉及  **取值范围**： - center：表示中心站点的公网边界组 - 边缘站点名称：表示边缘站点的公网边界组  **默认取值**： 不涉及

        :param public_border_group: The public_border_group of this CreateMasterSlavePoolOption.
        :type public_border_group: str
        """
        self._public_border_group = public_border_group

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
        if not isinstance(other, CreateMasterSlavePoolOption):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other

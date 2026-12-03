# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ScheduledEventDetail:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'type': 'str',
        'cluster_id': 'str',
        'hypernode_id': 'str',
        'node_infos': 'list[ScheduledEventNodeInfo]',
        'description': 'str',
        'id': 'str',
        'publish_time': 'str',
        'start_time': 'str',
        'finish_time': 'str',
        'not_before': 'datetime',
        'not_before_deadline': 'datetime',
        'status': 'str'
    }

    attribute_map = {
        'type': 'type',
        'cluster_id': 'cluster_id',
        'hypernode_id': 'hypernode_id',
        'node_infos': 'node_infos',
        'description': 'description',
        'id': 'id',
        'publish_time': 'publish_time',
        'start_time': 'start_time',
        'finish_time': 'finish_time',
        'not_before': 'not_before',
        'not_before_deadline': 'not_before_deadline',
        'status': 'status'
    }

    def __init__(self, type=None, cluster_id=None, hypernode_id=None, node_infos=None, description=None, id=None, publish_time=None, start_time=None, finish_time=None, not_before=None, not_before_deadline=None, status=None):
        r"""ScheduledEventDetail

        The model defined in huaweicloud sdk

        :param type: **参数解释**: 事件类型。 **取值范围**:  - redeploy：重部署 - system-maintenance：系统维护 - localdisk-recovery：本地盘换盘 - unhealthy-maintenance: 亚健康维护 
        :type type: str
        :param cluster_id: **参数解释**: 集群ID，可以从查询集群列表接口的响应中获取。 **取值范围**: 不涉及。 
        :type cluster_id: str
        :param hypernode_id: **参数解释**: 超节点ID，可以从查询超节点列表接口的响应中获取。 **取值范围**: 不涉及。 
        :type hypernode_id: str
        :param node_infos: **参数解释**: 计划事件节点信息列表。 **取值范围**: 不涉及。 
        :type node_infos: list[:class:`huaweicloudsdkaics.v2.ScheduledEventNodeInfo`]
        :param description: **参数解释**: 事件描述。 **取值范围**: 1~256个字符。 
        :type description: str
        :param id: **参数解释**: 计划事件ID，可以从查询计划事件列表接口的响应中获取。 **取值范围**: 不涉及。 
        :type id: str
        :param publish_time: **参数解释**: 事件发布时间。 **取值范围**: 格式为yyyy-MM-dd&#39;T&#39;HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 
        :type publish_time: str
        :param start_time: **参数解释**: 事件开始时间。 **取值范围**: 格式为yyyy-MM-dd&#39;T&#39;HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 
        :type start_time: str
        :param finish_time: **参数解释**: 事件完成时间。 **取值范围**: 格式为yyyy-MM-dd&#39;T&#39;HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 
        :type finish_time: str
        :param not_before: **参数解释**: 事件计划执行开始时间。 **取值范围**: 格式为yyyy-MM-dd&#39;T&#39;HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 
        :type not_before: datetime
        :param not_before_deadline: **参数解释**: 事件计划执行开始时间deadline。 **取值范围**: 格式为yyyy-MM-dd&#39;T&#39;HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 
        :type not_before_deadline: datetime
        :param status: **参数解释**: 事件状态。 **取值范围**:  - inquiring：待授权 - scheduled：待执行 - executing：执行中 - completed：已完成 - failed：失败 - canceled：已取消 
        :type status: str
        """
        
        

        self._type = None
        self._cluster_id = None
        self._hypernode_id = None
        self._node_infos = None
        self._description = None
        self._id = None
        self._publish_time = None
        self._start_time = None
        self._finish_time = None
        self._not_before = None
        self._not_before_deadline = None
        self._status = None
        self.discriminator = None

        self.type = type
        if cluster_id is not None:
            self.cluster_id = cluster_id
        if hypernode_id is not None:
            self.hypernode_id = hypernode_id
        self.node_infos = node_infos
        if description is not None:
            self.description = description
        self.id = id
        if publish_time is not None:
            self.publish_time = publish_time
        if start_time is not None:
            self.start_time = start_time
        if finish_time is not None:
            self.finish_time = finish_time
        if not_before is not None:
            self.not_before = not_before
        if not_before_deadline is not None:
            self.not_before_deadline = not_before_deadline
        if status is not None:
            self.status = status

    @property
    def type(self):
        r"""Gets the type of this ScheduledEventDetail.

        **参数解释**: 事件类型。 **取值范围**:  - redeploy：重部署 - system-maintenance：系统维护 - localdisk-recovery：本地盘换盘 - unhealthy-maintenance: 亚健康维护 

        :return: The type of this ScheduledEventDetail.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this ScheduledEventDetail.

        **参数解释**: 事件类型。 **取值范围**:  - redeploy：重部署 - system-maintenance：系统维护 - localdisk-recovery：本地盘换盘 - unhealthy-maintenance: 亚健康维护 

        :param type: The type of this ScheduledEventDetail.
        :type type: str
        """
        self._type = type

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this ScheduledEventDetail.

        **参数解释**: 集群ID，可以从查询集群列表接口的响应中获取。 **取值范围**: 不涉及。 

        :return: The cluster_id of this ScheduledEventDetail.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this ScheduledEventDetail.

        **参数解释**: 集群ID，可以从查询集群列表接口的响应中获取。 **取值范围**: 不涉及。 

        :param cluster_id: The cluster_id of this ScheduledEventDetail.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def hypernode_id(self):
        r"""Gets the hypernode_id of this ScheduledEventDetail.

        **参数解释**: 超节点ID，可以从查询超节点列表接口的响应中获取。 **取值范围**: 不涉及。 

        :return: The hypernode_id of this ScheduledEventDetail.
        :rtype: str
        """
        return self._hypernode_id

    @hypernode_id.setter
    def hypernode_id(self, hypernode_id):
        r"""Sets the hypernode_id of this ScheduledEventDetail.

        **参数解释**: 超节点ID，可以从查询超节点列表接口的响应中获取。 **取值范围**: 不涉及。 

        :param hypernode_id: The hypernode_id of this ScheduledEventDetail.
        :type hypernode_id: str
        """
        self._hypernode_id = hypernode_id

    @property
    def node_infos(self):
        r"""Gets the node_infos of this ScheduledEventDetail.

        **参数解释**: 计划事件节点信息列表。 **取值范围**: 不涉及。 

        :return: The node_infos of this ScheduledEventDetail.
        :rtype: list[:class:`huaweicloudsdkaics.v2.ScheduledEventNodeInfo`]
        """
        return self._node_infos

    @node_infos.setter
    def node_infos(self, node_infos):
        r"""Sets the node_infos of this ScheduledEventDetail.

        **参数解释**: 计划事件节点信息列表。 **取值范围**: 不涉及。 

        :param node_infos: The node_infos of this ScheduledEventDetail.
        :type node_infos: list[:class:`huaweicloudsdkaics.v2.ScheduledEventNodeInfo`]
        """
        self._node_infos = node_infos

    @property
    def description(self):
        r"""Gets the description of this ScheduledEventDetail.

        **参数解释**: 事件描述。 **取值范围**: 1~256个字符。 

        :return: The description of this ScheduledEventDetail.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this ScheduledEventDetail.

        **参数解释**: 事件描述。 **取值范围**: 1~256个字符。 

        :param description: The description of this ScheduledEventDetail.
        :type description: str
        """
        self._description = description

    @property
    def id(self):
        r"""Gets the id of this ScheduledEventDetail.

        **参数解释**: 计划事件ID，可以从查询计划事件列表接口的响应中获取。 **取值范围**: 不涉及。 

        :return: The id of this ScheduledEventDetail.
        :rtype: str
        """
        return self._id

    @id.setter
    def id(self, id):
        r"""Sets the id of this ScheduledEventDetail.

        **参数解释**: 计划事件ID，可以从查询计划事件列表接口的响应中获取。 **取值范围**: 不涉及。 

        :param id: The id of this ScheduledEventDetail.
        :type id: str
        """
        self._id = id

    @property
    def publish_time(self):
        r"""Gets the publish_time of this ScheduledEventDetail.

        **参数解释**: 事件发布时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :return: The publish_time of this ScheduledEventDetail.
        :rtype: str
        """
        return self._publish_time

    @publish_time.setter
    def publish_time(self, publish_time):
        r"""Sets the publish_time of this ScheduledEventDetail.

        **参数解释**: 事件发布时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :param publish_time: The publish_time of this ScheduledEventDetail.
        :type publish_time: str
        """
        self._publish_time = publish_time

    @property
    def start_time(self):
        r"""Gets the start_time of this ScheduledEventDetail.

        **参数解释**: 事件开始时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :return: The start_time of this ScheduledEventDetail.
        :rtype: str
        """
        return self._start_time

    @start_time.setter
    def start_time(self, start_time):
        r"""Sets the start_time of this ScheduledEventDetail.

        **参数解释**: 事件开始时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :param start_time: The start_time of this ScheduledEventDetail.
        :type start_time: str
        """
        self._start_time = start_time

    @property
    def finish_time(self):
        r"""Gets the finish_time of this ScheduledEventDetail.

        **参数解释**: 事件完成时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :return: The finish_time of this ScheduledEventDetail.
        :rtype: str
        """
        return self._finish_time

    @finish_time.setter
    def finish_time(self, finish_time):
        r"""Sets the finish_time of this ScheduledEventDetail.

        **参数解释**: 事件完成时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :param finish_time: The finish_time of this ScheduledEventDetail.
        :type finish_time: str
        """
        self._finish_time = finish_time

    @property
    def not_before(self):
        r"""Gets the not_before of this ScheduledEventDetail.

        **参数解释**: 事件计划执行开始时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :return: The not_before of this ScheduledEventDetail.
        :rtype: datetime
        """
        return self._not_before

    @not_before.setter
    def not_before(self, not_before):
        r"""Sets the not_before of this ScheduledEventDetail.

        **参数解释**: 事件计划执行开始时间。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :param not_before: The not_before of this ScheduledEventDetail.
        :type not_before: datetime
        """
        self._not_before = not_before

    @property
    def not_before_deadline(self):
        r"""Gets the not_before_deadline of this ScheduledEventDetail.

        **参数解释**: 事件计划执行开始时间deadline。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :return: The not_before_deadline of this ScheduledEventDetail.
        :rtype: datetime
        """
        return self._not_before_deadline

    @not_before_deadline.setter
    def not_before_deadline(self, not_before_deadline):
        r"""Sets the not_before_deadline of this ScheduledEventDetail.

        **参数解释**: 事件计划执行开始时间deadline。 **取值范围**: 格式为yyyy-MM-dd'T'HH:mm:ss.SSSXXX。例如：2026-05-22T06:30:45.123Z。 

        :param not_before_deadline: The not_before_deadline of this ScheduledEventDetail.
        :type not_before_deadline: datetime
        """
        self._not_before_deadline = not_before_deadline

    @property
    def status(self):
        r"""Gets the status of this ScheduledEventDetail.

        **参数解释**: 事件状态。 **取值范围**:  - inquiring：待授权 - scheduled：待执行 - executing：执行中 - completed：已完成 - failed：失败 - canceled：已取消 

        :return: The status of this ScheduledEventDetail.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ScheduledEventDetail.

        **参数解释**: 事件状态。 **取值范围**:  - inquiring：待授权 - scheduled：待执行 - executing：执行中 - completed：已完成 - failed：失败 - canceled：已取消 

        :param status: The status of this ScheduledEventDetail.
        :type status: str
        """
        self._status = status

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
        if not isinstance(other, ScheduledEventDetail):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other

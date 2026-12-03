# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListNodesRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'limit': 'int',
        'marker': 'str',
        'cluster_id': 'str',
        'hyper_group_id': 'str',
        'hypernode_id': 'str',
        'hypernode_ids': 'list[str]',
        'node_ids': 'list[str]',
        'node_type': 'str',
        'name': 'str',
        'availability_zone_id': 'str',
        'status': 'str',
        'tags': 'list[str]',
        'arch': 'str',
        'generation': 'str',
        'node_category': 'str'
    }

    attribute_map = {
        'limit': 'limit',
        'marker': 'marker',
        'cluster_id': 'cluster_id',
        'hyper_group_id': 'hyper_group_id',
        'hypernode_id': 'hypernode_id',
        'hypernode_ids': 'hypernode_ids',
        'node_ids': 'node_ids',
        'node_type': 'node_type',
        'name': 'name',
        'availability_zone_id': 'availability_zone_id',
        'status': 'status',
        'tags': 'tags',
        'arch': 'arch',
        'generation': 'generation',
        'node_category': 'node_category'
    }

    def __init__(self, limit=None, marker=None, cluster_id=None, hyper_group_id=None, hypernode_id=None, hypernode_ids=None, node_ids=None, node_type=None, name=None, availability_zone_id=None, status=None, tags=None, arch=None, generation=None, node_category=None):
        r"""ListNodesRequest

        The model defined in huaweicloud sdk

        :param limit: **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 
        :type limit: int
        :param marker: **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 
        :type marker: str
        :param cluster_id: **参数解释**: 集群唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type cluster_id: str
        :param hyper_group_id: **参数解释**: 超节点组唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type hyper_group_id: str
        :param hypernode_id: **参数解释**: 超节点唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type hypernode_id: str
        :param hypernode_ids: **参数解释**: 超节点ID列表，按指定超节点ID批量搜索。 **约束限制**: 与hypernode_id（单值）互斥，同时传入返回400。传空数组（[]）返回400 Bad Request。 **取值范围**: 1~100个超节点ID。 **默认取值**: 不涉及。 
        :type hypernode_ids: list[str]
        :param node_ids: **参数解释**: 节点ID列表，按指定节点ID批量搜索。 **约束限制**: 与node_id（单值）互斥，同时传入返回400。传空数组（[]）返回400 Bad Request。 **取值范围**: 1~100个节点ID。 **默认取值**: 不涉及。 
        :type node_ids: list[str]
        :param node_type: **参数解释** : 节点规格。 **约束限制** : 不涉及。 **取值范围** : 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 **默认取值** : 不涉及。 
        :type node_type: str
        :param name: **参数解释** : 节点名称。 **约束限制** : 不涉及。 **取值范围** : 长度1-128，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 **默认取值** : 不涉及。 
        :type name: str
        :param availability_zone_id: **参数解释** : 节点所属可用区。 **约束限制** : 不涉及。 **取值范围** : 长度1-128，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 **默认取值** : 不涉及。 
        :type availability_zone_id: str
        :param status: **参数解释** : 节点状态。 **约束限制** : 不涉及。 **取值范围**:  - PROVISIONING：节点发放中。 - RUNNING：节点运行中。 - STOPPING：节点停止中。 - TERMINATING：节点删除中。 - STOPPED：节点已停止。 - STARTING：节点启动中。 - ERROR：错误，需要运维人员干预。 - REBOOTING：节点重启中。 - REIMAGING：节点切换镜像中。 - REINSTALLING：节点重装中。 - REDEPLOYING：节点重部署中。  **默认取值**: 不涉及。 
        :type status: str
        :param tags: **参数解释** : 节点标签，格式为tags&#x3D;key,value&amp;tags&#x3D;key1,value1。 **约束限制** : 1~20个。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 
        :type tags: list[str]
        :param arch: **参数解释**: CPU架构，按指定架构过滤资源。 **约束限制**: 不涉及。 **取值范围**: cpu架构类型枚举值：ARM。 **默认取值**: 不涉及。 
        :type arch: str
        :param generation: **参数解释**: 规格代次，按指定代次过滤资源。 **约束限制**: 不涉及。 **取值范围**: 规格（芯片）代次枚举值：A5（Ascend5）。 **默认取值**: 不涉及。 
        :type generation: str
        :param node_category: **参数解释**: 节点类别，默认所有均查询。 **约束限制**: 不涉及。 **取值范围**:  - NODE: 单节点（非超节点下节点）。 - HYPERNODE_NODE: 超节点下的节点。  **默认取值**: 不涉及。 
        :type node_category: str
        """
        
        

        self._limit = None
        self._marker = None
        self._cluster_id = None
        self._hyper_group_id = None
        self._hypernode_id = None
        self._hypernode_ids = None
        self._node_ids = None
        self._node_type = None
        self._name = None
        self._availability_zone_id = None
        self._status = None
        self._tags = None
        self._arch = None
        self._generation = None
        self._node_category = None
        self.discriminator = None

        if limit is not None:
            self.limit = limit
        if marker is not None:
            self.marker = marker
        if cluster_id is not None:
            self.cluster_id = cluster_id
        if hyper_group_id is not None:
            self.hyper_group_id = hyper_group_id
        if hypernode_id is not None:
            self.hypernode_id = hypernode_id
        if hypernode_ids is not None:
            self.hypernode_ids = hypernode_ids
        if node_ids is not None:
            self.node_ids = node_ids
        if node_type is not None:
            self.node_type = node_type
        if name is not None:
            self.name = name
        if availability_zone_id is not None:
            self.availability_zone_id = availability_zone_id
        if status is not None:
            self.status = status
        if tags is not None:
            self.tags = tags
        if arch is not None:
            self.arch = arch
        if generation is not None:
            self.generation = generation
        if node_category is not None:
            self.node_category = node_category

    @property
    def limit(self):
        r"""Gets the limit of this ListNodesRequest.

        **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 

        :return: The limit of this ListNodesRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListNodesRequest.

        **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 

        :param limit: The limit of this ListNodesRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def marker(self):
        r"""Gets the marker of this ListNodesRequest.

        **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :return: The marker of this ListNodesRequest.
        :rtype: str
        """
        return self._marker

    @marker.setter
    def marker(self, marker):
        r"""Sets the marker of this ListNodesRequest.

        **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :param marker: The marker of this ListNodesRequest.
        :type marker: str
        """
        self._marker = marker

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this ListNodesRequest.

        **参数解释**: 集群唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The cluster_id of this ListNodesRequest.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this ListNodesRequest.

        **参数解释**: 集群唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param cluster_id: The cluster_id of this ListNodesRequest.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def hyper_group_id(self):
        r"""Gets the hyper_group_id of this ListNodesRequest.

        **参数解释**: 超节点组唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The hyper_group_id of this ListNodesRequest.
        :rtype: str
        """
        return self._hyper_group_id

    @hyper_group_id.setter
    def hyper_group_id(self, hyper_group_id):
        r"""Sets the hyper_group_id of this ListNodesRequest.

        **参数解释**: 超节点组唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param hyper_group_id: The hyper_group_id of this ListNodesRequest.
        :type hyper_group_id: str
        """
        self._hyper_group_id = hyper_group_id

    @property
    def hypernode_id(self):
        r"""Gets the hypernode_id of this ListNodesRequest.

        **参数解释**: 超节点唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The hypernode_id of this ListNodesRequest.
        :rtype: str
        """
        return self._hypernode_id

    @hypernode_id.setter
    def hypernode_id(self, hypernode_id):
        r"""Sets the hypernode_id of this ListNodesRequest.

        **参数解释**: 超节点唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param hypernode_id: The hypernode_id of this ListNodesRequest.
        :type hypernode_id: str
        """
        self._hypernode_id = hypernode_id

    @property
    def hypernode_ids(self):
        r"""Gets the hypernode_ids of this ListNodesRequest.

        **参数解释**: 超节点ID列表，按指定超节点ID批量搜索。 **约束限制**: 与hypernode_id（单值）互斥，同时传入返回400。传空数组（[]）返回400 Bad Request。 **取值范围**: 1~100个超节点ID。 **默认取值**: 不涉及。 

        :return: The hypernode_ids of this ListNodesRequest.
        :rtype: list[str]
        """
        return self._hypernode_ids

    @hypernode_ids.setter
    def hypernode_ids(self, hypernode_ids):
        r"""Sets the hypernode_ids of this ListNodesRequest.

        **参数解释**: 超节点ID列表，按指定超节点ID批量搜索。 **约束限制**: 与hypernode_id（单值）互斥，同时传入返回400。传空数组（[]）返回400 Bad Request。 **取值范围**: 1~100个超节点ID。 **默认取值**: 不涉及。 

        :param hypernode_ids: The hypernode_ids of this ListNodesRequest.
        :type hypernode_ids: list[str]
        """
        self._hypernode_ids = hypernode_ids

    @property
    def node_ids(self):
        r"""Gets the node_ids of this ListNodesRequest.

        **参数解释**: 节点ID列表，按指定节点ID批量搜索。 **约束限制**: 与node_id（单值）互斥，同时传入返回400。传空数组（[]）返回400 Bad Request。 **取值范围**: 1~100个节点ID。 **默认取值**: 不涉及。 

        :return: The node_ids of this ListNodesRequest.
        :rtype: list[str]
        """
        return self._node_ids

    @node_ids.setter
    def node_ids(self, node_ids):
        r"""Sets the node_ids of this ListNodesRequest.

        **参数解释**: 节点ID列表，按指定节点ID批量搜索。 **约束限制**: 与node_id（单值）互斥，同时传入返回400。传空数组（[]）返回400 Bad Request。 **取值范围**: 1~100个节点ID。 **默认取值**: 不涉及。 

        :param node_ids: The node_ids of this ListNodesRequest.
        :type node_ids: list[str]
        """
        self._node_ids = node_ids

    @property
    def node_type(self):
        r"""Gets the node_type of this ListNodesRequest.

        **参数解释** : 节点规格。 **约束限制** : 不涉及。 **取值范围** : 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值** : 不涉及。 

        :return: The node_type of this ListNodesRequest.
        :rtype: str
        """
        return self._node_type

    @node_type.setter
    def node_type(self, node_type):
        r"""Sets the node_type of this ListNodesRequest.

        **参数解释** : 节点规格。 **约束限制** : 不涉及。 **取值范围** : 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值** : 不涉及。 

        :param node_type: The node_type of this ListNodesRequest.
        :type node_type: str
        """
        self._node_type = node_type

    @property
    def name(self):
        r"""Gets the name of this ListNodesRequest.

        **参数解释** : 节点名称。 **约束限制** : 不涉及。 **取值范围** : 长度1-128，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值** : 不涉及。 

        :return: The name of this ListNodesRequest.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ListNodesRequest.

        **参数解释** : 节点名称。 **约束限制** : 不涉及。 **取值范围** : 长度1-128，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值** : 不涉及。 

        :param name: The name of this ListNodesRequest.
        :type name: str
        """
        self._name = name

    @property
    def availability_zone_id(self):
        r"""Gets the availability_zone_id of this ListNodesRequest.

        **参数解释** : 节点所属可用区。 **约束限制** : 不涉及。 **取值范围** : 长度1-128，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值** : 不涉及。 

        :return: The availability_zone_id of this ListNodesRequest.
        :rtype: str
        """
        return self._availability_zone_id

    @availability_zone_id.setter
    def availability_zone_id(self, availability_zone_id):
        r"""Sets the availability_zone_id of this ListNodesRequest.

        **参数解释** : 节点所属可用区。 **约束限制** : 不涉及。 **取值范围** : 长度1-128，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值** : 不涉及。 

        :param availability_zone_id: The availability_zone_id of this ListNodesRequest.
        :type availability_zone_id: str
        """
        self._availability_zone_id = availability_zone_id

    @property
    def status(self):
        r"""Gets the status of this ListNodesRequest.

        **参数解释** : 节点状态。 **约束限制** : 不涉及。 **取值范围**:  - PROVISIONING：节点发放中。 - RUNNING：节点运行中。 - STOPPING：节点停止中。 - TERMINATING：节点删除中。 - STOPPED：节点已停止。 - STARTING：节点启动中。 - ERROR：错误，需要运维人员干预。 - REBOOTING：节点重启中。 - REIMAGING：节点切换镜像中。 - REINSTALLING：节点重装中。 - REDEPLOYING：节点重部署中。  **默认取值**: 不涉及。 

        :return: The status of this ListNodesRequest.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ListNodesRequest.

        **参数解释** : 节点状态。 **约束限制** : 不涉及。 **取值范围**:  - PROVISIONING：节点发放中。 - RUNNING：节点运行中。 - STOPPING：节点停止中。 - TERMINATING：节点删除中。 - STOPPED：节点已停止。 - STARTING：节点启动中。 - ERROR：错误，需要运维人员干预。 - REBOOTING：节点重启中。 - REIMAGING：节点切换镜像中。 - REINSTALLING：节点重装中。 - REDEPLOYING：节点重部署中。  **默认取值**: 不涉及。 

        :param status: The status of this ListNodesRequest.
        :type status: str
        """
        self._status = status

    @property
    def tags(self):
        r"""Gets the tags of this ListNodesRequest.

        **参数解释** : 节点标签，格式为tags=key,value&tags=key1,value1。 **约束限制** : 1~20个。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 

        :return: The tags of this ListNodesRequest.
        :rtype: list[str]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this ListNodesRequest.

        **参数解释** : 节点标签，格式为tags=key,value&tags=key1,value1。 **约束限制** : 1~20个。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 

        :param tags: The tags of this ListNodesRequest.
        :type tags: list[str]
        """
        self._tags = tags

    @property
    def arch(self):
        r"""Gets the arch of this ListNodesRequest.

        **参数解释**: CPU架构，按指定架构过滤资源。 **约束限制**: 不涉及。 **取值范围**: cpu架构类型枚举值：ARM。 **默认取值**: 不涉及。 

        :return: The arch of this ListNodesRequest.
        :rtype: str
        """
        return self._arch

    @arch.setter
    def arch(self, arch):
        r"""Sets the arch of this ListNodesRequest.

        **参数解释**: CPU架构，按指定架构过滤资源。 **约束限制**: 不涉及。 **取值范围**: cpu架构类型枚举值：ARM。 **默认取值**: 不涉及。 

        :param arch: The arch of this ListNodesRequest.
        :type arch: str
        """
        self._arch = arch

    @property
    def generation(self):
        r"""Gets the generation of this ListNodesRequest.

        **参数解释**: 规格代次，按指定代次过滤资源。 **约束限制**: 不涉及。 **取值范围**: 规格（芯片）代次枚举值：A5（Ascend5）。 **默认取值**: 不涉及。 

        :return: The generation of this ListNodesRequest.
        :rtype: str
        """
        return self._generation

    @generation.setter
    def generation(self, generation):
        r"""Sets the generation of this ListNodesRequest.

        **参数解释**: 规格代次，按指定代次过滤资源。 **约束限制**: 不涉及。 **取值范围**: 规格（芯片）代次枚举值：A5（Ascend5）。 **默认取值**: 不涉及。 

        :param generation: The generation of this ListNodesRequest.
        :type generation: str
        """
        self._generation = generation

    @property
    def node_category(self):
        r"""Gets the node_category of this ListNodesRequest.

        **参数解释**: 节点类别，默认所有均查询。 **约束限制**: 不涉及。 **取值范围**:  - NODE: 单节点（非超节点下节点）。 - HYPERNODE_NODE: 超节点下的节点。  **默认取值**: 不涉及。 

        :return: The node_category of this ListNodesRequest.
        :rtype: str
        """
        return self._node_category

    @node_category.setter
    def node_category(self, node_category):
        r"""Sets the node_category of this ListNodesRequest.

        **参数解释**: 节点类别，默认所有均查询。 **约束限制**: 不涉及。 **取值范围**:  - NODE: 单节点（非超节点下节点）。 - HYPERNODE_NODE: 超节点下的节点。  **默认取值**: 不涉及。 

        :param node_category: The node_category of this ListNodesRequest.
        :type node_category: str
        """
        self._node_category = node_category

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
        if not isinstance(other, ListNodesRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other

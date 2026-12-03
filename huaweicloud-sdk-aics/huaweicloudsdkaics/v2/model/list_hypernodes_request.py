# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListHypernodesRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'cluster_id': 'str',
        'hyper_group_id': 'str',
        'hypernode_ids': 'list[str]',
        'hypernode_type': 'str',
        'name': 'str',
        'arch': 'str',
        'generation': 'str',
        'status': 'str',
        'limit': 'int',
        'marker': 'str'
    }

    attribute_map = {
        'cluster_id': 'cluster_id',
        'hyper_group_id': 'hyper_group_id',
        'hypernode_ids': 'hypernode_ids',
        'hypernode_type': 'hypernode_type',
        'name': 'name',
        'arch': 'arch',
        'generation': 'generation',
        'status': 'status',
        'limit': 'limit',
        'marker': 'marker'
    }

    def __init__(self, cluster_id=None, hyper_group_id=None, hypernode_ids=None, hypernode_type=None, name=None, arch=None, generation=None, status=None, limit=None, marker=None):
        r"""ListHypernodesRequest

        The model defined in huaweicloud sdk

        :param cluster_id: **参数解释**: 集群唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type cluster_id: str
        :param hyper_group_id: **参数解释**: 超节点组唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 
        :type hyper_group_id: str
        :param hypernode_ids: **参数解释**: 超节点ID列表，按指定超节点ID批量搜索。 **约束限制**: 与hypernode_id（单值）互斥，同时传入返回400。传空数组（[]）返回400 Bad Request。 **取值范围**: 1~100个超节点ID。 **默认取值**: 不涉及。 
        :type hypernode_ids: list[str]
        :param hypernode_type: **参数解释**: 超节点规格。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 **默认取值**: 不涉及。 
        :type hypernode_type: str
        :param name: **参数解释**: 超节点名称。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 **默认取值**: 不涉及。 
        :type name: str
        :param arch: **参数解释**: CPU架构，按指定架构过滤资源。 **约束限制**: 不涉及。 **取值范围**: cpu架构类型枚举值：ARM。 **默认取值**: 不涉及。 
        :type arch: str
        :param generation: **参数解释**: 规格代次，按指定代次过滤资源。 **约束限制**: 不涉及。 **取值范围**: 规格（芯片）代次枚举值：A5（Ascend5）。 **默认取值**: 不涉及。 
        :type generation: str
        :param status: **参数解释** : 超节点状态，按状态过滤查询。 **约束限制** : 不涉及。 **取值范围**:  - PROVISIONING：超节点创建请求已被接受，但是仍在创建过程中。 - ACTIVE：超节点处于活动状态，其资源可被使用。 - ERROR：超节点创建失败。 - TERMINATING：超节点资源释放中。 - TERMINATE_ERROR：超节点资源释放失败。  **默认取值**: 不涉及。 
        :type status: str
        :param limit: **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 
        :type limit: int
        :param marker: **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 
        :type marker: str
        """
        
        

        self._cluster_id = None
        self._hyper_group_id = None
        self._hypernode_ids = None
        self._hypernode_type = None
        self._name = None
        self._arch = None
        self._generation = None
        self._status = None
        self._limit = None
        self._marker = None
        self.discriminator = None

        if cluster_id is not None:
            self.cluster_id = cluster_id
        if hyper_group_id is not None:
            self.hyper_group_id = hyper_group_id
        if hypernode_ids is not None:
            self.hypernode_ids = hypernode_ids
        if hypernode_type is not None:
            self.hypernode_type = hypernode_type
        if name is not None:
            self.name = name
        if arch is not None:
            self.arch = arch
        if generation is not None:
            self.generation = generation
        if status is not None:
            self.status = status
        if limit is not None:
            self.limit = limit
        if marker is not None:
            self.marker = marker

    @property
    def cluster_id(self):
        r"""Gets the cluster_id of this ListHypernodesRequest.

        **参数解释**: 集群唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The cluster_id of this ListHypernodesRequest.
        :rtype: str
        """
        return self._cluster_id

    @cluster_id.setter
    def cluster_id(self, cluster_id):
        r"""Sets the cluster_id of this ListHypernodesRequest.

        **参数解释**: 集群唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param cluster_id: The cluster_id of this ListHypernodesRequest.
        :type cluster_id: str
        """
        self._cluster_id = cluster_id

    @property
    def hyper_group_id(self):
        r"""Gets the hyper_group_id of this ListHypernodesRequest.

        **参数解释**: 超节点组唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :return: The hyper_group_id of this ListHypernodesRequest.
        :rtype: str
        """
        return self._hyper_group_id

    @hyper_group_id.setter
    def hyper_group_id(self, hyper_group_id):
        r"""Sets the hyper_group_id of this ListHypernodesRequest.

        **参数解释**: 超节点组唯一标识UUID。 **约束限制**: 不涉及。 **取值范围**: UUID格式，[a-fA-F0-9]{8}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{4}-[a-fA-F0-9]{12}。 **默认取值**: 不涉及。 

        :param hyper_group_id: The hyper_group_id of this ListHypernodesRequest.
        :type hyper_group_id: str
        """
        self._hyper_group_id = hyper_group_id

    @property
    def hypernode_ids(self):
        r"""Gets the hypernode_ids of this ListHypernodesRequest.

        **参数解释**: 超节点ID列表，按指定超节点ID批量搜索。 **约束限制**: 与hypernode_id（单值）互斥，同时传入返回400。传空数组（[]）返回400 Bad Request。 **取值范围**: 1~100个超节点ID。 **默认取值**: 不涉及。 

        :return: The hypernode_ids of this ListHypernodesRequest.
        :rtype: list[str]
        """
        return self._hypernode_ids

    @hypernode_ids.setter
    def hypernode_ids(self, hypernode_ids):
        r"""Sets the hypernode_ids of this ListHypernodesRequest.

        **参数解释**: 超节点ID列表，按指定超节点ID批量搜索。 **约束限制**: 与hypernode_id（单值）互斥，同时传入返回400。传空数组（[]）返回400 Bad Request。 **取值范围**: 1~100个超节点ID。 **默认取值**: 不涉及。 

        :param hypernode_ids: The hypernode_ids of this ListHypernodesRequest.
        :type hypernode_ids: list[str]
        """
        self._hypernode_ids = hypernode_ids

    @property
    def hypernode_type(self):
        r"""Gets the hypernode_type of this ListHypernodesRequest.

        **参数解释**: 超节点规格。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :return: The hypernode_type of this ListHypernodesRequest.
        :rtype: str
        """
        return self._hypernode_type

    @hypernode_type.setter
    def hypernode_type(self, hypernode_type):
        r"""Sets the hypernode_type of this ListHypernodesRequest.

        **参数解释**: 超节点规格。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :param hypernode_type: The hypernode_type of this ListHypernodesRequest.
        :type hypernode_type: str
        """
        self._hypernode_type = hypernode_type

    @property
    def name(self):
        r"""Gets the name of this ListHypernodesRequest.

        **参数解释**: 超节点名称。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :return: The name of this ListHypernodesRequest.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ListHypernodesRequest.

        **参数解释**: 超节点名称。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :param name: The name of this ListHypernodesRequest.
        :type name: str
        """
        self._name = name

    @property
    def arch(self):
        r"""Gets the arch of this ListHypernodesRequest.

        **参数解释**: CPU架构，按指定架构过滤资源。 **约束限制**: 不涉及。 **取值范围**: cpu架构类型枚举值：ARM。 **默认取值**: 不涉及。 

        :return: The arch of this ListHypernodesRequest.
        :rtype: str
        """
        return self._arch

    @arch.setter
    def arch(self, arch):
        r"""Sets the arch of this ListHypernodesRequest.

        **参数解释**: CPU架构，按指定架构过滤资源。 **约束限制**: 不涉及。 **取值范围**: cpu架构类型枚举值：ARM。 **默认取值**: 不涉及。 

        :param arch: The arch of this ListHypernodesRequest.
        :type arch: str
        """
        self._arch = arch

    @property
    def generation(self):
        r"""Gets the generation of this ListHypernodesRequest.

        **参数解释**: 规格代次，按指定代次过滤资源。 **约束限制**: 不涉及。 **取值范围**: 规格（芯片）代次枚举值：A5（Ascend5）。 **默认取值**: 不涉及。 

        :return: The generation of this ListHypernodesRequest.
        :rtype: str
        """
        return self._generation

    @generation.setter
    def generation(self, generation):
        r"""Sets the generation of this ListHypernodesRequest.

        **参数解释**: 规格代次，按指定代次过滤资源。 **约束限制**: 不涉及。 **取值范围**: 规格（芯片）代次枚举值：A5（Ascend5）。 **默认取值**: 不涉及。 

        :param generation: The generation of this ListHypernodesRequest.
        :type generation: str
        """
        self._generation = generation

    @property
    def status(self):
        r"""Gets the status of this ListHypernodesRequest.

        **参数解释** : 超节点状态，按状态过滤查询。 **约束限制** : 不涉及。 **取值范围**:  - PROVISIONING：超节点创建请求已被接受，但是仍在创建过程中。 - ACTIVE：超节点处于活动状态，其资源可被使用。 - ERROR：超节点创建失败。 - TERMINATING：超节点资源释放中。 - TERMINATE_ERROR：超节点资源释放失败。  **默认取值**: 不涉及。 

        :return: The status of this ListHypernodesRequest.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ListHypernodesRequest.

        **参数解释** : 超节点状态，按状态过滤查询。 **约束限制** : 不涉及。 **取值范围**:  - PROVISIONING：超节点创建请求已被接受，但是仍在创建过程中。 - ACTIVE：超节点处于活动状态，其资源可被使用。 - ERROR：超节点创建失败。 - TERMINATING：超节点资源释放中。 - TERMINATE_ERROR：超节点资源释放失败。  **默认取值**: 不涉及。 

        :param status: The status of this ListHypernodesRequest.
        :type status: str
        """
        self._status = status

    @property
    def limit(self):
        r"""Gets the limit of this ListHypernodesRequest.

        **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 

        :return: The limit of this ListHypernodesRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListHypernodesRequest.

        **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 

        :param limit: The limit of this ListHypernodesRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def marker(self):
        r"""Gets the marker of this ListHypernodesRequest.

        **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :return: The marker of this ListHypernodesRequest.
        :rtype: str
        """
        return self._marker

    @marker.setter
    def marker(self, marker):
        r"""Sets the marker of this ListHypernodesRequest.

        **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :param marker: The marker of this ListHypernodesRequest.
        :type marker: str
        """
        self._marker = marker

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
        if not isinstance(other, ListHypernodesRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other

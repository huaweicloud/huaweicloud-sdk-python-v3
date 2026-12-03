# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ListImagesRequest:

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
        'image_ids': 'list[str]',
        'name': 'str',
        'arch': 'str',
        'hypernode_type_id': 'str',
        'node_type_id': 'str',
        'status': 'str'
    }

    attribute_map = {
        'limit': 'limit',
        'marker': 'marker',
        'image_ids': 'image_ids',
        'name': 'name',
        'arch': 'arch',
        'hypernode_type_id': 'hypernode_type_id',
        'node_type_id': 'node_type_id',
        'status': 'status'
    }

    def __init__(self, limit=None, marker=None, image_ids=None, name=None, arch=None, hypernode_type_id=None, node_type_id=None, status=None):
        r"""ListImagesRequest

        The model defined in huaweicloud sdk

        :param limit: **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 
        :type limit: int
        :param marker: **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 
        :type marker: str
        :param image_ids: IMS镜像业务ID列表，按指定镜像批量搜索。 与id（CMCS主键ID）互斥，同时传入返回400。 1~100个IMS镜像ID。 
        :type image_ids: list[str]
        :param name: **参数解释**: 镜像名称。 **约束限制**: 不涉及。 **取值范围**: 长度为1-128个字符，支持中文、英文、数字及下划线（_）、中划线（-）、点（.），可包含空格，但首尾不能为空格。 **默认取值**: 不涉及。 
        :type name: str
        :param arch: **参数解释**: CPU架构，按指定架构过滤资源。 **约束限制**: 不涉及。 **取值范围**: cpu架构类型枚举值：ARM。 **默认取值**: 不涉及。 
        :type arch: str
        :param hypernode_type_id: **参数解释**: 超节点规格ID。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 **默认取值**: 不涉及。 
        :type hypernode_type_id: str
        :param node_type_id: **参数解释**: 节点规格ID。 **约束限制**: 与 hypernode_type_id 互斥，不能同时传入。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 **默认取值**: 不涉及。 
        :type node_type_id: str
        :param status: **参数解释**: 镜像状态。 **约束限制**: 不涉及。 **取值范围**:  - ACTIVE：镜像可用。 - INACTIVE：镜像不可用。  **默认取值**: 不涉及。 
        :type status: str
        """
        
        

        self._limit = None
        self._marker = None
        self._image_ids = None
        self._name = None
        self._arch = None
        self._hypernode_type_id = None
        self._node_type_id = None
        self._status = None
        self.discriminator = None

        if limit is not None:
            self.limit = limit
        if marker is not None:
            self.marker = marker
        if image_ids is not None:
            self.image_ids = image_ids
        if name is not None:
            self.name = name
        if arch is not None:
            self.arch = arch
        if hypernode_type_id is not None:
            self.hypernode_type_id = hypernode_type_id
        if node_type_id is not None:
            self.node_type_id = node_type_id
        if status is not None:
            self.status = status

    @property
    def limit(self):
        r"""Gets the limit of this ListImagesRequest.

        **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 

        :return: The limit of this ListImagesRequest.
        :rtype: int
        """
        return self._limit

    @limit.setter
    def limit(self, limit):
        r"""Sets the limit of this ListImagesRequest.

        **参数解释**: 分页查询单页记录数量。 **约束限制**: 不涉及。 **取值范围**: 1~100。 **默认取值**: 20。 

        :param limit: The limit of this ListImagesRequest.
        :type limit: int
        """
        self._limit = limit

    @property
    def marker(self):
        r"""Gets the marker of this ListImagesRequest.

        **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :return: The marker of this ListImagesRequest.
        :rtype: str
        """
        return self._marker

    @marker.setter
    def marker(self, marker):
        r"""Sets the marker of this ListImagesRequest.

        **参数解释**: 分页标记，本次请求获取该标记后的资源，base64编码。 **约束限制**: 不涉及。 **取值范围**: 不涉及。 **默认取值**: 不涉及。 

        :param marker: The marker of this ListImagesRequest.
        :type marker: str
        """
        self._marker = marker

    @property
    def image_ids(self):
        r"""Gets the image_ids of this ListImagesRequest.

        IMS镜像业务ID列表，按指定镜像批量搜索。 与id（CMCS主键ID）互斥，同时传入返回400。 1~100个IMS镜像ID。 

        :return: The image_ids of this ListImagesRequest.
        :rtype: list[str]
        """
        return self._image_ids

    @image_ids.setter
    def image_ids(self, image_ids):
        r"""Sets the image_ids of this ListImagesRequest.

        IMS镜像业务ID列表，按指定镜像批量搜索。 与id（CMCS主键ID）互斥，同时传入返回400。 1~100个IMS镜像ID。 

        :param image_ids: The image_ids of this ListImagesRequest.
        :type image_ids: list[str]
        """
        self._image_ids = image_ids

    @property
    def name(self):
        r"""Gets the name of this ListImagesRequest.

        **参数解释**: 镜像名称。 **约束限制**: 不涉及。 **取值范围**: 长度为1-128个字符，支持中文、英文、数字及下划线（_）、中划线（-）、点（.），可包含空格，但首尾不能为空格。 **默认取值**: 不涉及。 

        :return: The name of this ListImagesRequest.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this ListImagesRequest.

        **参数解释**: 镜像名称。 **约束限制**: 不涉及。 **取值范围**: 长度为1-128个字符，支持中文、英文、数字及下划线（_）、中划线（-）、点（.），可包含空格，但首尾不能为空格。 **默认取值**: 不涉及。 

        :param name: The name of this ListImagesRequest.
        :type name: str
        """
        self._name = name

    @property
    def arch(self):
        r"""Gets the arch of this ListImagesRequest.

        **参数解释**: CPU架构，按指定架构过滤资源。 **约束限制**: 不涉及。 **取值范围**: cpu架构类型枚举值：ARM。 **默认取值**: 不涉及。 

        :return: The arch of this ListImagesRequest.
        :rtype: str
        """
        return self._arch

    @arch.setter
    def arch(self, arch):
        r"""Sets the arch of this ListImagesRequest.

        **参数解释**: CPU架构，按指定架构过滤资源。 **约束限制**: 不涉及。 **取值范围**: cpu架构类型枚举值：ARM。 **默认取值**: 不涉及。 

        :param arch: The arch of this ListImagesRequest.
        :type arch: str
        """
        self._arch = arch

    @property
    def hypernode_type_id(self):
        r"""Gets the hypernode_type_id of this ListImagesRequest.

        **参数解释**: 超节点规格ID。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :return: The hypernode_type_id of this ListImagesRequest.
        :rtype: str
        """
        return self._hypernode_type_id

    @hypernode_type_id.setter
    def hypernode_type_id(self, hypernode_type_id):
        r"""Sets the hypernode_type_id of this ListImagesRequest.

        **参数解释**: 超节点规格ID。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :param hypernode_type_id: The hypernode_type_id of this ListImagesRequest.
        :type hypernode_type_id: str
        """
        self._hypernode_type_id = hypernode_type_id

    @property
    def node_type_id(self):
        r"""Gets the node_type_id of this ListImagesRequest.

        **参数解释**: 节点规格ID。 **约束限制**: 与 hypernode_type_id 互斥，不能同时传入。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :return: The node_type_id of this ListImagesRequest.
        :rtype: str
        """
        return self._node_type_id

    @node_type_id.setter
    def node_type_id(self, node_type_id):
        r"""Sets the node_type_id of this ListImagesRequest.

        **参数解释**: 节点规格ID。 **约束限制**: 与 hypernode_type_id 互斥，不能同时传入。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :param node_type_id: The node_type_id of this ListImagesRequest.
        :type node_type_id: str
        """
        self._node_type_id = node_type_id

    @property
    def status(self):
        r"""Gets the status of this ListImagesRequest.

        **参数解释**: 镜像状态。 **约束限制**: 不涉及。 **取值范围**:  - ACTIVE：镜像可用。 - INACTIVE：镜像不可用。  **默认取值**: 不涉及。 

        :return: The status of this ListImagesRequest.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this ListImagesRequest.

        **参数解释**: 镜像状态。 **约束限制**: 不涉及。 **取值范围**:  - ACTIVE：镜像可用。 - INACTIVE：镜像不可用。  **默认取值**: 不涉及。 

        :param status: The status of this ListImagesRequest.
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
        if not isinstance(other, ListImagesRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other

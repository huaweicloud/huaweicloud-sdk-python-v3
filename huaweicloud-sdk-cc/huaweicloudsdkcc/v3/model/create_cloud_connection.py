# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CreateCloudConnection:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'name': 'str',
        'description': 'str',
        'enterprise_project_id': 'str',
        'used_scene': 'str',
        'tags': 'list[Tag]',
        'sync_tag': 'list[str]'
    }

    attribute_map = {
        'name': 'name',
        'description': 'description',
        'enterprise_project_id': 'enterprise_project_id',
        'used_scene': 'used_scene',
        'tags': 'tags',
        'sync_tag': 'sync_tag'
    }

    def __init__(self, name=None, description=None, enterprise_project_id=None, used_scene=None, tags=None, sync_tag=None):
        r"""CreateCloudConnection

        The model defined in huaweicloud sdk

        :param name: 实例名称。
        :type name: str
        :param description: 实例描述。不支持 &lt;&gt;。
        :type description: str
        :param enterprise_project_id: 实例所属企业项目ID。
        :type enterprise_project_id: str
        :param used_scene: - 参数解释：云连接实例的使用场景，用于标识云连接实例主要服务的业务类型。 - 约束限制：不涉及。 - 取值范围：   - vpc: 虚拟私有云，用于连接VPC网络，实现跨区域VPC互联   - er: 企业路由器 - 默认取值：vpc。
        :type used_scene: str
        :param tags: 实例标签。
        :type tags: list[:class:`huaweicloudsdkcc.v3.Tag`]
        :param sync_tag: - 参数解释：云连接实例的同步标签，用于标识需要同步的资源类型。 - 约束限制：不涉及。 - 取值范围：   - gcb: 同步全域互联带宽 - 默认取值：无。
        :type sync_tag: list[str]
        """
        
        

        self._name = None
        self._description = None
        self._enterprise_project_id = None
        self._used_scene = None
        self._tags = None
        self._sync_tag = None
        self.discriminator = None

        self.name = name
        if description is not None:
            self.description = description
        if enterprise_project_id is not None:
            self.enterprise_project_id = enterprise_project_id
        if used_scene is not None:
            self.used_scene = used_scene
        if tags is not None:
            self.tags = tags
        if sync_tag is not None:
            self.sync_tag = sync_tag

    @property
    def name(self):
        r"""Gets the name of this CreateCloudConnection.

        实例名称。

        :return: The name of this CreateCloudConnection.
        :rtype: str
        """
        return self._name

    @name.setter
    def name(self, name):
        r"""Sets the name of this CreateCloudConnection.

        实例名称。

        :param name: The name of this CreateCloudConnection.
        :type name: str
        """
        self._name = name

    @property
    def description(self):
        r"""Gets the description of this CreateCloudConnection.

        实例描述。不支持 <>。

        :return: The description of this CreateCloudConnection.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this CreateCloudConnection.

        实例描述。不支持 <>。

        :param description: The description of this CreateCloudConnection.
        :type description: str
        """
        self._description = description

    @property
    def enterprise_project_id(self):
        r"""Gets the enterprise_project_id of this CreateCloudConnection.

        实例所属企业项目ID。

        :return: The enterprise_project_id of this CreateCloudConnection.
        :rtype: str
        """
        return self._enterprise_project_id

    @enterprise_project_id.setter
    def enterprise_project_id(self, enterprise_project_id):
        r"""Sets the enterprise_project_id of this CreateCloudConnection.

        实例所属企业项目ID。

        :param enterprise_project_id: The enterprise_project_id of this CreateCloudConnection.
        :type enterprise_project_id: str
        """
        self._enterprise_project_id = enterprise_project_id

    @property
    def used_scene(self):
        r"""Gets the used_scene of this CreateCloudConnection.

        - 参数解释：云连接实例的使用场景，用于标识云连接实例主要服务的业务类型。 - 约束限制：不涉及。 - 取值范围：   - vpc: 虚拟私有云，用于连接VPC网络，实现跨区域VPC互联   - er: 企业路由器 - 默认取值：vpc。

        :return: The used_scene of this CreateCloudConnection.
        :rtype: str
        """
        return self._used_scene

    @used_scene.setter
    def used_scene(self, used_scene):
        r"""Sets the used_scene of this CreateCloudConnection.

        - 参数解释：云连接实例的使用场景，用于标识云连接实例主要服务的业务类型。 - 约束限制：不涉及。 - 取值范围：   - vpc: 虚拟私有云，用于连接VPC网络，实现跨区域VPC互联   - er: 企业路由器 - 默认取值：vpc。

        :param used_scene: The used_scene of this CreateCloudConnection.
        :type used_scene: str
        """
        self._used_scene = used_scene

    @property
    def tags(self):
        r"""Gets the tags of this CreateCloudConnection.

        实例标签。

        :return: The tags of this CreateCloudConnection.
        :rtype: list[:class:`huaweicloudsdkcc.v3.Tag`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this CreateCloudConnection.

        实例标签。

        :param tags: The tags of this CreateCloudConnection.
        :type tags: list[:class:`huaweicloudsdkcc.v3.Tag`]
        """
        self._tags = tags

    @property
    def sync_tag(self):
        r"""Gets the sync_tag of this CreateCloudConnection.

        - 参数解释：云连接实例的同步标签，用于标识需要同步的资源类型。 - 约束限制：不涉及。 - 取值范围：   - gcb: 同步全域互联带宽 - 默认取值：无。

        :return: The sync_tag of this CreateCloudConnection.
        :rtype: list[str]
        """
        return self._sync_tag

    @sync_tag.setter
    def sync_tag(self, sync_tag):
        r"""Sets the sync_tag of this CreateCloudConnection.

        - 参数解释：云连接实例的同步标签，用于标识需要同步的资源类型。 - 约束限制：不涉及。 - 取值范围：   - gcb: 同步全域互联带宽 - 默认取值：无。

        :param sync_tag: The sync_tag of this CreateCloudConnection.
        :type sync_tag: list[str]
        """
        self._sync_tag = sync_tag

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
        if not isinstance(other, CreateCloudConnection):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other

# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class UpdateCoreEnvironmentRequestBody:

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
        'container_image_url': 'str',
        'storage_config': 'CoreEnvironmentStorageConfig',
        'tags': 'list[CoreAgentTagItem]'
    }

    attribute_map = {
        'description': 'description',
        'container_image_url': 'container_image_url',
        'storage_config': 'storage_config',
        'tags': 'tags'
    }

    def __init__(self, description=None, container_image_url=None, storage_config=None, tags=None):
        r"""UpdateCoreEnvironmentRequestBody

        The model defined in huaweicloud sdk

        :param description: **参数解释**： 环境描述信息。 **约束限制**： 不涉及。 **取值范围**： 长度为0-4096个字符。 **默认取值**： 不涉及。
        :type description: str
        :param container_image_url: **参数解释**： 自定义镜像URL，指定运行时使用的容器镜像。 **约束限制**： 不涉及。 **取值范围**： 长度为0-512个字符。 **默认取值**： 不涉及。
        :type container_image_url: str
        :param storage_config: 
        :type storage_config: :class:`huaweicloudsdkagentarts.v1.CoreEnvironmentStorageConfig`
        :param tags: **参数解释**： 标签列表，用于资源分类和权限控制。 **约束限制**： 最多50个标签。 **取值范围**： 不涉及。 **默认取值**： 不涉及。
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentTagItem`]
        """
        
        

        self._description = None
        self._container_image_url = None
        self._storage_config = None
        self._tags = None
        self.discriminator = None

        if description is not None:
            self.description = description
        if container_image_url is not None:
            self.container_image_url = container_image_url
        if storage_config is not None:
            self.storage_config = storage_config
        if tags is not None:
            self.tags = tags

    @property
    def description(self):
        r"""Gets the description of this UpdateCoreEnvironmentRequestBody.

        **参数解释**： 环境描述信息。 **约束限制**： 不涉及。 **取值范围**： 长度为0-4096个字符。 **默认取值**： 不涉及。

        :return: The description of this UpdateCoreEnvironmentRequestBody.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this UpdateCoreEnvironmentRequestBody.

        **参数解释**： 环境描述信息。 **约束限制**： 不涉及。 **取值范围**： 长度为0-4096个字符。 **默认取值**： 不涉及。

        :param description: The description of this UpdateCoreEnvironmentRequestBody.
        :type description: str
        """
        self._description = description

    @property
    def container_image_url(self):
        r"""Gets the container_image_url of this UpdateCoreEnvironmentRequestBody.

        **参数解释**： 自定义镜像URL，指定运行时使用的容器镜像。 **约束限制**： 不涉及。 **取值范围**： 长度为0-512个字符。 **默认取值**： 不涉及。

        :return: The container_image_url of this UpdateCoreEnvironmentRequestBody.
        :rtype: str
        """
        return self._container_image_url

    @container_image_url.setter
    def container_image_url(self, container_image_url):
        r"""Sets the container_image_url of this UpdateCoreEnvironmentRequestBody.

        **参数解释**： 自定义镜像URL，指定运行时使用的容器镜像。 **约束限制**： 不涉及。 **取值范围**： 长度为0-512个字符。 **默认取值**： 不涉及。

        :param container_image_url: The container_image_url of this UpdateCoreEnvironmentRequestBody.
        :type container_image_url: str
        """
        self._container_image_url = container_image_url

    @property
    def storage_config(self):
        r"""Gets the storage_config of this UpdateCoreEnvironmentRequestBody.

        :return: The storage_config of this UpdateCoreEnvironmentRequestBody.
        :rtype: :class:`huaweicloudsdkagentarts.v1.CoreEnvironmentStorageConfig`
        """
        return self._storage_config

    @storage_config.setter
    def storage_config(self, storage_config):
        r"""Sets the storage_config of this UpdateCoreEnvironmentRequestBody.

        :param storage_config: The storage_config of this UpdateCoreEnvironmentRequestBody.
        :type storage_config: :class:`huaweicloudsdkagentarts.v1.CoreEnvironmentStorageConfig`
        """
        self._storage_config = storage_config

    @property
    def tags(self):
        r"""Gets the tags of this UpdateCoreEnvironmentRequestBody.

        **参数解释**： 标签列表，用于资源分类和权限控制。 **约束限制**： 最多50个标签。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :return: The tags of this UpdateCoreEnvironmentRequestBody.
        :rtype: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentTagItem`]
        """
        return self._tags

    @tags.setter
    def tags(self, tags):
        r"""Sets the tags of this UpdateCoreEnvironmentRequestBody.

        **参数解释**： 标签列表，用于资源分类和权限控制。 **约束限制**： 最多50个标签。 **取值范围**： 不涉及。 **默认取值**： 不涉及。

        :param tags: The tags of this UpdateCoreEnvironmentRequestBody.
        :type tags: list[:class:`huaweicloudsdkagentarts.v1.CoreAgentTagItem`]
        """
        self._tags = tags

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
        if not isinstance(other, UpdateCoreEnvironmentRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other

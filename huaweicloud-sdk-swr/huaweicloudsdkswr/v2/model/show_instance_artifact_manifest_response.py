# coding: utf-8

from huaweicloudsdkcore.sdk_response import SdkResponse
from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowInstanceArtifactManifestResponse(SdkResponse):

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'schema_version': 'int',
        'media_type': 'str',
        'config': 'ManifestDescriptor',
        'layers': 'list[ManifestDescriptor]'
    }

    attribute_map = {
        'schema_version': 'schemaVersion',
        'media_type': 'mediaType',
        'config': 'config',
        'layers': 'layers'
    }

    def __init__(self, schema_version=None, media_type=None, config=None, layers=None):
        r"""ShowInstanceArtifactManifestResponse

        The model defined in huaweicloud sdk

        :param schema_version: Manifest的schema版本号
        :type schema_version: int
        :param media_type: Manifest的MIME类型
        :type media_type: str
        :param config: 
        :type config: :class:`huaweicloudsdkswr.v2.ManifestDescriptor`
        :param layers: Manifest引用的镜像层描述信息列表
        :type layers: list[:class:`huaweicloudsdkswr.v2.ManifestDescriptor`]
        """
        
        super().__init__()

        self._schema_version = None
        self._media_type = None
        self._config = None
        self._layers = None
        self.discriminator = None

        if schema_version is not None:
            self.schema_version = schema_version
        if media_type is not None:
            self.media_type = media_type
        if config is not None:
            self.config = config
        if layers is not None:
            self.layers = layers

    @property
    def schema_version(self):
        r"""Gets the schema_version of this ShowInstanceArtifactManifestResponse.

        Manifest的schema版本号

        :return: The schema_version of this ShowInstanceArtifactManifestResponse.
        :rtype: int
        """
        return self._schema_version

    @schema_version.setter
    def schema_version(self, schema_version):
        r"""Sets the schema_version of this ShowInstanceArtifactManifestResponse.

        Manifest的schema版本号

        :param schema_version: The schema_version of this ShowInstanceArtifactManifestResponse.
        :type schema_version: int
        """
        self._schema_version = schema_version

    @property
    def media_type(self):
        r"""Gets the media_type of this ShowInstanceArtifactManifestResponse.

        Manifest的MIME类型

        :return: The media_type of this ShowInstanceArtifactManifestResponse.
        :rtype: str
        """
        return self._media_type

    @media_type.setter
    def media_type(self, media_type):
        r"""Sets the media_type of this ShowInstanceArtifactManifestResponse.

        Manifest的MIME类型

        :param media_type: The media_type of this ShowInstanceArtifactManifestResponse.
        :type media_type: str
        """
        self._media_type = media_type

    @property
    def config(self):
        r"""Gets the config of this ShowInstanceArtifactManifestResponse.

        :return: The config of this ShowInstanceArtifactManifestResponse.
        :rtype: :class:`huaweicloudsdkswr.v2.ManifestDescriptor`
        """
        return self._config

    @config.setter
    def config(self, config):
        r"""Sets the config of this ShowInstanceArtifactManifestResponse.

        :param config: The config of this ShowInstanceArtifactManifestResponse.
        :type config: :class:`huaweicloudsdkswr.v2.ManifestDescriptor`
        """
        self._config = config

    @property
    def layers(self):
        r"""Gets the layers of this ShowInstanceArtifactManifestResponse.

        Manifest引用的镜像层描述信息列表

        :return: The layers of this ShowInstanceArtifactManifestResponse.
        :rtype: list[:class:`huaweicloudsdkswr.v2.ManifestDescriptor`]
        """
        return self._layers

    @layers.setter
    def layers(self, layers):
        r"""Sets the layers of this ShowInstanceArtifactManifestResponse.

        Manifest引用的镜像层描述信息列表

        :param layers: The layers of this ShowInstanceArtifactManifestResponse.
        :type layers: list[:class:`huaweicloudsdkswr.v2.ManifestDescriptor`]
        """
        self._layers = layers

    def to_dict(self):
        import warnings
        warnings.warn("ShowInstanceArtifactManifestResponse.to_dict() is deprecated and no longer maintained, "
                      "use to_json_object() to get the response content.", DeprecationWarning)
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
        if not isinstance(other, ShowInstanceArtifactManifestResponse):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
